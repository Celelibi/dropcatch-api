from copy import deepcopy
from enum import Enum
from dataclasses import dataclass
import logging
from typing import *
import urllib
import sys

import requests



class EnumCtor(Enum):
    """Provide a alternative constructornamed from_value. This is needed to be
    consistent with the generated dataclass constructors."""

    @classmethod
    def from_value(cls, value) -> Self:
        """An alternative constructor only useful when called from dataclasses'
        from_value."""
        return cls(value)

    def __str__(self):
        return self.name.lower()



class APIError(RuntimeError):
    """Exception class for every non-200 code returned."""

    def __init__(self, code: int, msg: str, info: object, res: requests.Response):
        super().__init__(f"{code}: {msg}")
        self.code = code
        self.msg = msg
        self.info = info
        self.response = res
        self.request = None

        if hasattr(res, "request"):
            self.request = res.request



@dataclass
class GetToken:
    """The token request to make to authorize your client

    List of fields:
    - client_id: string or None, The name of your api client
    - client_secret: string or None, The password for your api client
    """

    client_id: str
    client_secret: str

    @classmethod
    def from_value(cls, value) -> Self:
        """Create an instance from a JSONifiable object."""
        return cls(value['clientId'], value['clientSecret'])

    @property
    def value(self):
        """Returns a JSONifiable object."""
        return {
            'clientId': self.client_id,
            'clientSecret': self.client_secret,
        }

    desc = {
        "help": "The token request to make to authorize your client",
        "fields": [
            {
                "name": "client_id",
                "type": str,
                "help": "The name of your api client",
                "required": True,
            },
            {
                "name": "client_secret",
                "type": str,
                "help": "The password for your api client",
                "required": True,
            },
        ]
    }



@dataclass
class AuthorizeResponse:
    """No description for this type.

    List of fields:
    - token: string
    """

    token: str

    @classmethod
    def from_value(cls, value) -> Self:
        """Create an instance from a JSONifiable object."""
        return cls(value["token"])

    @property
    def value(self):
        """Returns a JSONifiable object."""
        return {"token": self.token}

    desc = {
        "help": None,
        "fields": [
            {
                "name": "token",
                "type": str,
                "help": "Authentication token",
            },
        ]
    }



@dataclass
class ProblemDetails:
    """No description for this type.

    List of fields:
    - type_: string or None
    - title: string or None
    - status: integer or None
    - detail: string or None
    - instance: string or None
    - extensions: object
    """

    type_: Optional[str]
    title: Optional[str]
    status: Optional[int]
    trace_id: Optional[str]
    errors: object
    desc = {
        "help": None,
        "fields": [
            {
                "name": "type_",
                "type": Optional[str],
                "help": None,
                "required": False,
                "default": None,
            },
            {
                "name": "title",
                "type": Optional[str],
                "help": None,
                "required": False,
                "default": None,
            },
            {
                "name": "status",
                "type": Optional[int],
                "help": None,
                "required": False,
                "default": None,
            },
            {
                "name": "trace_id",
                "type": Optional[str],
                "help": None,
                "required": False,
                "default": None,
            },
            {
                "name": "errors",
                "type": object,
                "help": None,
                "required": True,
            },
        ],
    }

    @classmethod
    def from_value(cls, value) -> Self:
        """Create an instance from a JSONifiable object."""

        return cls(value["type"], value["title"], value["status"],
                   value["traceId"], value["errors"])

    @property
    def value(self):
        """Returns a JSONifiable object."""

        d = {
            "type": self.type_,
            "title": self.title,
            "status": self.status,
            "traceId": self.trace_id,
            "errors": self.errors,
        }

        return d



class AuctionSort(EnumCtor):
    # pylint: disable=empty-docstring
    """"""

    DOMAIN_ASC = "DomainAsc"
    DOMAIN_DESC = "DomainDesc"
    END_TIME_ASC = "EndTimeAsc"
    END_TIME_DESC = "EndTimeDesc"
    HIGH_BID_ASC = "HighBidAsc"
    HIGH_BID_DESC = "HighBidDesc"
    HIGH_BIDDER_ASC = "HighBidderAsc"
    HIGH_BIDDER_DESC = "HighBidderDesc"
    BIDS_ASC = "BidsAsc"
    BIDS_DESC = "BidsDesc"
    MAX_BID_ASC = "MaxBidAsc"
    MAX_BID_DESC = "MaxBidDesc"



class AuctionType(EnumCtor):
    # pylint: disable=empty-docstring
    """"""

    DROPPED = "Dropped"
    PRIVATE_SELLER = "PrivateSeller"
    PRE_RELEASE = "PreRelease"



@dataclass
class Auction:
    # pylint: disable=too-many-instance-attributes
    """The auction returned matching the requested information

    List of fields:
    - auction_id: integer, Id of the auction
    - name: string or None, Domain name of the auction
    - end_time: string, Date and time when the auction ends. (This can be
      extended)
    - winning: boolean, Whether you are winning the auction or someone else is
    - highest_bidder: string or None, The alias of the current high bidder
    - highest_bidder_account_id: integer, The account id of the current high
      bidder
    - high_bidder_next_valid_bid: number, The lowest possible next bid for the
      winning auction participant
    - high_bid: number, The amount of the current highest bid
    - max_bid: number, Your max bid amount for use with proxy bidding
    - number_of_bidders: integer, The number of users participating in the
      auction
    - minimum_next_bid: number, The lowest possible next bid
    - bid_increment: number, Current Bid Increment
    - type_: AuctionType, Auction Type
    """

    auction_id: int
    name: Optional[str]
    end_time: str
    winning: bool
    highest_bidder_account_id: int
    high_bidder_next_valid_bid: float
    high_bid: float
    max_bid: float
    number_of_bidders: int
    minimum_next_bid: float
    bid_increment: float
    type_: "AuctionType"
    desc = {
        "help": "The auction returned matching the requested information",
        "fields": [
            {
                "name": "auction_id",
                "type": int,
                "help": "Id of the auction",
                "required": True,
            },
            {
                "name": "name",
                "type": Optional[str],
                "help": "Domain name of the auction",
                "required": False,
                "default": None,
            },
            {
                "name": "end_time",
                "type": str,
                "help": "Date and time when the auction ends. (This can be "
                        "extended)",
                "required": True,
            },
            {
                "name": "winning",
                "type": bool,
                "help": "Whether you are winning the auction or someone else is",
                "required": True,
            },
            {
                "name": "highest_bidder_account_id",
                "type": int,
                "help": "The account id of the current high bidder",
                "required": True,
            },
            {
                "name": "high_bidder_next_valid_bid",
                "type": float,
                "help": "The lowest possible next bid for the winning auction "
                        "participant",
                "required": True,
            },
            {
                "name": "high_bid",
                "type": float,
                "help": "The amount of the current highest bid",
                "required": True,
            },
            {
                "name": "max_bid",
                "type": float,
                "help": "Your max bid amount for use with proxy bidding",
                "required": True,
            },
            {
                "name": "number_of_bidders",
                "type": int,
                "help": "The number of users participating in the auction",
                "required": True,
            },
            {
                "name": "minimum_next_bid",
                "type": float,
                "help": "The lowest possible next bid",
                "required": True,
            },
            {
                "name": "bid_increment",
                "type": float,
                "help": "Current Bid Increment",
                "required": True,
            },
            {
                "name": "type_",
                "type": AuctionType,
                "help": "Auction Type",
                "required": True,
            },
        ],
    }

    @classmethod
    def from_value(cls, value) -> Self:
        """Create an instance from a JSONifiable object."""

        type_ = AuctionType.from_value(value["type"])

        return cls(value["auctionId"], value["name"], value["endTime"],
                   value["winning"], value["highestBidderAccountId"],
                   value["highBidderNextValidBid"], value["highBid"],
                   value["maxBid"], value["numberOfBidders"],
                   value["minimumNextBid"], value["bidIncrement"], type_)

    @property
    def value(self):
        """Returns a JSONifiable object."""

        return {
            "AuctionId": self.auction_id,
            "Name": self.name,
            "EndTime": self.end_time,
            "Winning": self.winning,
            "HighestBidderAccountId": self.highest_bidder_account_id,
            "HighBidderNextValidBid": self.high_bidder_next_valid_bid,
            "HighBid": self.high_bid,
            "MaxBid": self.max_bid,
            "NumberOfBidders": self.number_of_bidders,
            "MinimumNextBid": self.minimum_next_bid,
            "BidIncrement": self.bid_increment,
            "Type": self.type_.value,
        }



@dataclass
class Cursor:
    """A pair of tokens to iterate over lists of records.

    Hand-made class because DropCatch can't make an API description properly.

    List of fields:
    - previous: str or None: Token to access the previous page if any
    - next_: str or None: Token to access the next page if any
    """

    previous: Optional[str] = None
    next_: Optional[str] = None

    @classmethod
    def from_value(cls, value) -> Self:
        """Create an instance from a JSONifiable object."""

        return cls(value.get("previous"), value.get("next"))

    @property
    def value(self):
        """Returns a JSONifiable object."""

        return {
            "previous": self.previous,
            "next": self.next_,
        }

    desc = {
        "help": "A pair of tokens to iterate over a list of records.",
        "fields": [
            {
                "name": "previous",
                "type": Optional[str],
                "help": "Token to access the previous page if any",
                "required": False,
                "default": None,
            },
            {
                "name": "next_",
                "type": str,
                "help": "Token to access the next page if any",
                "required": False,
                "default": None,
            },
        ],
    }



@dataclass
class AuctionList:
    """A list of Auction objects as returned by the server.

    Hand-made class because DropCatch can't make an API description properly.

    List of fields:
    - items: array of Auction: List of returned auctions
    - total_records: int: Yotal number of records
    - cursor: Cursor or None: Tokens to navigate the pagination
    """

    items: list[Auction]
    total_records: int
    cursor: Optional[Cursor] = None

    @classmethod
    def from_value(cls, value) -> Self:
        """Create an instance from a JSONifiable object."""

        items = [Auction.from_value(v) for v in value["items"]]
        cursor = value.get("cursor")
        if cursor is not None:
            cursor = Cursor.from_value(cursor)
        return cls(items, value["totalRecords"], cursor)

    @property
    def value(self):
        """Returns a JSONifiable object."""

        cursor = None
        if self.cursor is not None:
            cursor = cursor.value

        return {
            "items": [v.value for v in self.items],
            "totalRecords": self.total_records,
            "cursor": cursor,
        }

    desc = {
        "help": "A list of Auction objects as returned by the server.",
        "fields": [
            {
                "name": "items",
                "type": list[Auction],
                "help": "List of returned auctions",
                "required": True,
            },
            {
                "name": "total_records",
                "type": int,
                "help": "Total number of records",
                "required": False,
                "default": None,
            },
            {
                "name": "cursor",
                "type": Optional[Cursor],
                "help": "Tokens to navigate the pagination",
                "required": False,
                "default": None,
            },
        ],
    }



class AuctionBidSort(EnumCtor):
    # pylint: disable=empty-docstring
    """"""

    HIGH_BID_ASC = "HighBidAsc"
    HIGH_BID_DESC = "HighBidDesc"
    BIDDER_ASC = "BidderAsc"
    BIDDER_DESC = "BidderDesc"



@dataclass
class AuctionBid:
    """No description for this type.

    List of fields:
    - alias: string or None
    - account_id: string or None
    - amount: number
    - is_proxy: boolean
    - is_high_bid: boolean
    - bid_order: integer
    - created: string
    """

    alias: Optional[str]
    account_id: Optional[str]
    amount: float
    is_proxy: bool
    is_high_bid: bool
    bid_order: int
    created: str
    desc = {
        "help": None,
        "fields": [
            {
                "name": "alias",
                "type": Optional[str],
                "help": None,
                "required": False,
                "default": None,
            },
            {
                "name": "account_id",
                "type": Optional[str],
                "help": None,
                "required": False,
                "default": None,
            },
            {
                "name": "amount",
                "type": float,
                "help": None,
                "required": True,
            },
            {
                "name": "is_proxy",
                "type": bool,
                "help": None,
                "required": True,
            },
            {
                "name": "is_high_bid",
                "type": bool,
                "help": None,
                "required": True,
            },
            {
                "name": "bid_order",
                "type": int,
                "help": None,
                "required": True,
            },
            {
                "name": "created",
                "type": str,
                "help": None,
                "required": True,
            },
        ],
    }

    @classmethod
    def from_value(cls, value) -> Self:
        """Create an instance from a JSONifiable object."""

        return cls(value["alias"], value["accountId"], value["amount"],
                   value["isProxy"], value["isHighBid"], value["bidOrder"],
                   value["created"])

    @property
    def value(self):
        """Returns a JSONifiable object."""

        d = {
            "alias": self.alias,
            "accountId": self.account_id,
            "amount": self.amount,
            "isProxy": self.is_proxy,
            "isHighBid": self.is_high_bid,
            "bidOrder": self.bid_order,
            "created": self.created,
        }

        return d



@dataclass
class AuctionBidsResult:
    """No description for this type.

    List of fields:
    - bids: array of AuctionBid or None
    - number_of_bids: integer
    - number_of_bidders: integer
    """

    bids: Optional[list[AuctionBid]]
    number_of_bids: int
    number_of_bidders: int
    desc = {
        "help": None,
        "fields": [
            {
                "name": "bids",
                "type": Optional[list[AuctionBid]],
                "help": None,
                "required": False,
                "default": None,
            },
            {
                "name": "number_of_bids",
                "type": int,
                "help": None,
                "required": True,
            },
            {
                "name": "number_of_bidders",
                "type": int,
                "help": None,
                "required": True,
            },
        ],
    }

    @classmethod
    def from_value(cls, value) -> Self:
        """Create an instance from a JSONifiable object."""

        bids = value["bids"]
        if bids is not None:
            bids = [AuctionBid.from_value(v) for v in bids]

        return cls(bids, value["numberOfBids"], value["numberOfBidders"])

    @property
    def value(self):
        """Returns a JSONifiable object."""

        d = {
            "bids": None,
            "numberOfBids": self.number_of_bids,
            "numberOfBidders": self.number_of_bidders,
        }

        if self.bids is not None:
            d["bids"] = [v.value for v in self.bids]

        return d



class HistorySort(EnumCtor):
    # pylint: disable=empty-docstring
    """"""

    DOMAIN_ASC = "DomainAsc"
    DOMAIN_DESC = "DomainDesc"
    AMOUNT_ASC = "AmountAsc"
    AMOUNT_DESC = "AmountDesc"
    STATUS_ASC = "StatusAsc"
    STATUS_DESC = "StatusDesc"
    UPDATED_ASC = "UpdatedAsc"
    UPDATED_DESC = "UpdatedDesc"



class HistoryStatus(EnumCtor):
    # pylint: disable=empty-docstring
    """"""

    IN_AUCTION = "InAuction"
    AUCTION_WON = "AuctionWon"
    AUCTION_LOST = "AuctionLost"
    MISSED = "Missed"
    SUCCESSFUL = "Successful"
    LOST_PREEMPT_DISCOUNT = "LostPreemptDiscount"
    LOST_PREEMPT_PARTNER = "LostPreemptPartner"
    LOST_PREEMPT_STANDARD = "LostPreemptStandard"
    PURCHASED = "Purchased"
    SUSPENDED = "Suspended"



class HistoryType(EnumCtor):
    # pylint: disable=empty-docstring
    """"""

    AUCTION = "Auction"
    BACKORDER = "Backorder"



@dataclass
class HistorySearchItem:
    """The historical item returned matching the requested information

    List of fields:
    - domain: string or None
    - amount: number
    - date: string
    - result: HistoryStatus or None
    - type_: HistoryType
    - reference_id: integer
    """

    domain: Optional[str]
    amount: float
    date: str
    result: Optional[HistoryStatus]
    type_: HistoryType
    reference_id: int
    desc = {
        "help": "The historical item returned matching the requested "
         "information",
        "fields": [
            {
                "name": "domain",
                "type": Optional[str],
                "help": None,
                "required": False,
                "default": None,
            },
            {
                "name": "amount",
                "type": float,
                "help": None,
                "required": True,
            },
            {
                "name": "date",
                "type": str,
                "help": None,
                "required": True,
            },
            {
                "name": "result",
                "type": Optional[HistoryStatus],
                "help": None,
                "required": False,
                "default": None,
            },
            {
                "name": "type_",
                "type": HistoryType,
                "help": None,
                "required": True,
            },
            {
                "name": "reference_id",
                "type": int,
                "help": None,
                "required": True,
            },
        ],
    }

    @classmethod
    def from_value(cls, value) -> Self:
        """Create an instance from a JSONifiable object."""

        type_ = HistoryType.from_value(value["type"])

        return cls(value["domain"], value["amount"], value["date"],
                   value["result"], type_, value["referenceId"])

    @property
    def value(self):
        """Returns a JSONifiable object."""

        d = {
            "domain": self.domain,
            "amount": self.amount,
            "date": self.date,
            "result": self.result,
            "type": self.type_.value,
            "referenceId": self.reference_id,
        }

        return d



@dataclass
class HistorySearchItemList:
    """A list of HistorySearchItem objects as returned by the server.

    Hand-made class because DropCatch can't make an API description properly.

    List of fields:
    - items: array of HistorySearchItem: List of returned auctions
    - total_records: int: Yotal number of records
    - cursor: Cursor or None: Tokens to navigate the pagination
    """

    items: list[HistorySearchItem]
    total_records: int
    cursor: Optional[Cursor] = None

    @classmethod
    def from_value(cls, value) -> Self:
        """Create an instance from a JSONifiable object."""

        items = [HistorySearchItem.from_value(v) for v in value["items"]]
        cursor = value.get("cursor")
        if cursor is not None:
            cursor = Cursor.from_value(cursor)
        return cls(items, value["totalRecords"], cursor)

    @property
    def value(self):
        """Returns a JSONifiable object."""

        cursor = None
        if self.cursor is not None:
            cursor = cursor.value

        return {
            "items": [v.value for v in self.items],
            "totalRecords": self.total_records,
            "cursor": cursor,
        }

    desc = {
        "help": "A list of HistorySearchItem objects as returned by the server.",
        "fields": [
            {
                "name": "items",
                "type": list[HistorySearchItem],
                "help": "List of returned history records",
                "required": True,
            },
            {
                "name": "total_records",
                "type": int,
                "help": "Total number of records",
                "required": False,
                "default": None,
            },
            {
                "name": "cursor",
                "type": Optional[Cursor],
                "help": "Tokens to navigate the pagination",
                "required": False,
                "default": None,
            },
        ],
    }



class DropCatchIterator:
    """An iterable class to wrap dataclasses that define fields items and
    cursor."""

    def __init__(self, itbl, batch):
        self._itbl = itbl
        self._it = iter(batch.items)

    def __iter__(self):
        return self

    def __next__(self):
        try:
            return next(self._it)
        except StopIteration:
            pass

        batch = self._itbl.get_next_batch()
        self._it = iter(batch.items)
        return next(self._it)



class DropCatchIterable:
    """An iterable class to wrap dataclasses that define fields items and
    cursor. It is also responsible for fetching the next batch of results."""

    def __init__(self, batch, fun, args, kwargs):
        self._current_batch = batch
        self._fun = fun
        self._args = args
        self._kwargs = kwargs

        if "next_" in self._kwargs:
            logging.warning("kwargs key 'next_' will be overriden")
            del self._kwargs["next_"]

    @property
    def total_records(self):
        return self._current_batch.total_records

    @property
    def items_type(self):
        bt = type(self._current_batch)
        itemsdesc = next(iter(f for f in bt.desc["fields"] if f["name"] == "items"))
        itemstype, = get_args(itemsdesc["type"])
        return itemstype

    def __iter__(self):
        return DropCatchIterator(self, self._current_batch)

    def get_next_batch(self):
        if self._current_batch.cursor is None:
            raise StopIteration
        if self._current_batch.cursor.next_ is None:
            raise StopIteration

        next_ = self._current_batch.cursor.next_
        self._current_batch = self._fun(*self._args, next_=next_, **self._kwargs)
        return self._current_batch



class DropCatchRaw:
    """Base API for DropCatch. Implements direct calls and merely perform type
    (un)serialization."""

    base_url = "https://api.dropcatch.com"
    endpoints = {}



    def __init__(self, *args: list[Any], **kwargs: dict[str, Any]):
        self._session = requests.Session(*args, **kwargs)


    def request(self, method: str, path: str, **kwargs: dict[str, Any]) -> requests.Response:
        """Wrapper around requests.Session.request. Prepend the path with the
        base URL."""

        url = urllib.parse.urljoin(self.base_url, path)
        return self._session.request(method.upper(), url, **kwargs)


    def get(self, path: str, **kwargs: dict[str, Any]) -> requests.Response:
        """Shorthand for self.request("GET", path, **kwargs)."""
        return self.request("GET", path, **kwargs)


    def post(self, path: str, **kwargs: dict[str, Any]) -> requests.Response:
        """Shorthand for self.request("POST", path, **kwargs)."""
        return self.request("POST", path, **kwargs)


    def put(self, path: str, **kwargs: dict[str, Any]) -> requests.Response:
        """Shorthand for self.request("PUT", path, **kwargs)."""
        return self.request("PUT", path, **kwargs)


    def delete(self, path: str, **kwargs: dict[str, Any]) -> requests.Response:
        """Shorthand for self.request("DELETE", path, **kwargs)."""
        return self.request("DELETE", path, **kwargs)



    def authorize(self, request: GetToken, **kwargs: dict[str, Any]) -> AuthorizeResponse:
        """
        Required arguments:
        - request: GetToken
        """

        if "json" in kwargs:
            request = kwargs.pop("json")
        else:
            request = request.value

        res = self.post('/Authorize', json=request, **kwargs)

        if res.status_code == 200:
            return AuthorizeResponse.from_value(res.json())

        msg = "Unknown status code"
        value = res.content
        raise APIError(res.status_code, msg, value, res)


    endpoints["authorize"] = {
        "method": authorize,
        "help": None,
        "required_params": [
            {
                "name": "request",
                "type": GetToken,
                "help": None,
            },
        ],
        "optional_params": [],
        "return": {
            "type": AuthorizeResponse,
            "help": "",
        },
    }



    def get_auctions(self, search_term: Optional[str]=None, size: int=50,
                     previous: Optional[str]=None, next_: Optional[str]=None,
                     show_all_active: bool=False, has_bids: Optional[bool]=None,
                     end_time_max: Optional[str]=None,
                     end_time_min: Optional[str]=None,
                     tlds: Optional[list[str]]=None,
                     types: Optional[list[AuctionType]]=None,
                     high_bid_max: Optional[float]=None,
                     high_bid_min: Optional[float]=None,
                     sort: AuctionSort=AuctionSort.HIGH_BID_DESC,
                     **kwargs: dict[str, Any]) -> AuctionList:
        # pylint: disable=too-many-arguments,too-many-positional-arguments,too-many-locals,too-many-branches
        """Get a list of Auctions

        Find auctions based on a set of filters.
        Default list is all active auctions in which you are participating.
        Default minimum EndTime is the current date and time.

        Optional arguments:
        - search_term: string (default: None) Get auctions matching a search
          term
        - size: integer (default: 50) Number of results to return
        - previous: string (default: None) Token used for paging to the
          previous set of results
        - next_: string (default: None) Token used for paging to the next set
          of results
        - show_all_active: boolean (default: False) Show all active auctions,
          not just participating auctions. (default=false)
        - has_bids: boolean (default: None) Filter by auctions bids. (true =
          only auctions with bids, false = only auctions with no bids, none =
          unfiltered)
        - end_time_max: string (default: None) Maximum value
        - end_time_min: string (default: None) Minimum value
        - tlds: array of string (default: None) Types of top level domains to
          filter by. (Can choose multiple)
        - types: array of AuctionType (default: None) Types of auctions to
          filter by. (Can choose multiple)
        - high_bid_max: number (default: None) Maximum value
        - high_bid_min: number (default: None) Minimum value
        - sort: AuctionSort (default: HighBidDesc)
        """

        params = {
            "searchTerm": search_term,
            "size": size,
            "previous": previous,
            "next": next_,
            "showAllActive": show_all_active,
            "hasBids": has_bids,
            "endTime.Max": end_time_max,
            "endTime.Min": end_time_min,
            "tlds": tlds,
            "types": types,
            "highBid.Max": high_bid_max,
            "highBid.Min": high_bid_min,
            "sort": sort.value,
        }

        if params["types"] is not None:
            params["types"] = [v.value for v in types]

        if params["searchTerm"] is None:
            del params["searchTerm"]
        if params["size"] == 50:
            del params["size"]
        if params["previous"] is None:
            del params["previous"]
        if params["next"] is None:
            del params["next"]
        if params["showAllActive"] is False:
            del params["showAllActive"]
        if params["hasBids"] is None:
            del params["hasBids"]
        if params["endTime.Max"] is None:
            del params["endTime.Max"]
        if params["endTime.Min"] is None:
            del params["endTime.Min"]
        if params["tlds"] is None:
            del params["tlds"]
        if params["types"] is None:
            del params["types"]
        if params["highBid.Max"] is None:
            del params["highBid.Max"]
        if params["highBid.Min"] is None:
            del params["highBid.Min"]
        if params["sort"] == AuctionSort.HIGH_BID_DESC.value:
            del params["sort"]

        params.update(kwargs.pop("params", {}))

        res = self.get("/v2/auctions", params=params, **kwargs)

        if res.status_code == 200:
            return AuctionList.from_value(res.json())

        msg = "Unknown status code"
        value = res.content

        if res.status_code == 400:
            msg = "Invalid filters supplied"
            value = ProblemDetails.from_value(res.json())

        elif res.status_code == 401:
            msg = "Client needs to be authorized first"
            value = res.json()

        elif res.status_code == 404:
            msg = "No auctions matching filter criteria"
            value = ProblemDetails.from_value(res.json())

        elif res.status_code == 500:
            msg = "Internal Server Error"
            value = res.json()

        raise APIError(res.status_code, msg, value, res)

    endpoints["get_auctions"] = {
        "method": get_auctions,
        "help": "Get a list of Auctions\n\nFind auctions based on a set of "
        "filters.\nDefault list is all active auctions in which you are "
        "participating.\nDefault minimum EndTime is the current date and time.",
        "required_params": [],
        "optional_params": [
            {
                "name": "search_term",
                "type": Optional[str],
                "help": "Get auctions matching a search term",
                "default": None,
            },
            {
                "name": "size",
                "type": int,
                "help": "Number of results to return",
                "default": 50,
            },
            {
                "name": "previous",
                "type": Optional[str],
                "help": "Token used for paging to the previous set of results",
                "default": None,
            },
            {
                "name": "next_",
                "type": Optional[str],
                "help": "Token used for paging to the next set of results",
                "default": None,
            },
            {
                "name": "show_all_active",
                "type": bool,
                "help": "Show all active auctions, not just participating "
                        "auctions. (default=false)",
                "default": False,
            },
            {
                "name": "has_bids",
                "type": Optional[bool],
                "help": "Filter by auctions bids. (true = only auctions with "
                        "bids, false = only auctions with no bids, none = "
                        "unfiltered)",
                "default": None,
            },
            {
                "name": "end_time_max",
                "type": Optional[str],
                "help": "Maximum value",
                "default": None,
            },
            {
                "name": "end_time_min",
                "type": Optional[str],
                "help": "Minimum value",
                "default": None,
            },
            {
                "name": "tlds",
                "type": Optional[list[str]],
                "help": "Types of top level domains to filter by. (Can choose "
                        "multiple)",
                "default": None,
            },
            {
                "name": "types",
                "type": Optional[list[AuctionType]],
                "help": "Types of auctions to filter by. (Can choose multiple)",
                "default": None,
            },
            {
                "name": "high_bid_max",
                "type": Optional[float],
                "help": "Maximum value",
                "default": None,
            },
            {
                "name": "high_bid_min",
                "type": Optional[float],
                "help": "Minimum value",
                "default": None,
            },
            {
                "name": "sort",
                "type": AuctionSort,
                "help": None,
                "default": AuctionSort.HIGH_BID_DESC,
            },
        ],
        "return": {
            "type": AuctionList,
            "help": "Auctions found",
        },
    }


    def get_auction(self, id_: int, **kwargs: dict[str, Any]) -> Auction:
        """Get an Auction

        Find active auction by Id or Name.
        The auction must be active or one you have participated in previously.

        Required arguments:
        - id_: integer Id of the auction
        """

        res = self.get(f"/v2/auctions/{id_}", **kwargs)

        if res.status_code == 200:
            return Auction.from_value(res.json())

        msg = "Unknown status code"
        value = res.content

        if res.status_code == 400:
            msg = "Invalid Id supplied"
            value = ProblemDetails.from_value(res.json())

        elif res.status_code == 401:
            msg = "Client needs to be authorized first"
            value = res.json()

        elif res.status_code == 404:
            msg = "Auction not found"
            value = ProblemDetails.from_value(res.json())

        elif res.status_code == 500:
            msg = "Internal Server Error"
            value = res.json()

        raise APIError(res.status_code, msg, value, res)

    endpoints["get_auction"] = {
        "method": get_auction,
        "help": "Get an Auction\n\nFind active auction by Id or Name.\nThe "
        "auction must be active or one you have participated in previously.",
        "required_params": [
            {
                "name": "id_",
                "type": int,
                "help": "Id of the auction",
            },
        ],
        "optional_params": [],
        "return": {
            "type": Auction,
            "help": "Auction found",
        },
    }


    def get_bid_history(self, id_: int, size: int=50, page: int=1,
                        sort: AuctionBidSort=AuctionBidSort.HIGH_BID_DESC,
                        **kwargs: dict[str, Any]) -> AuctionBidsResult:
        # pylint: disable=too-many-arguments
        """Get the bid history for an auction

        Get a list of bids for a specific auction.

        Required arguments:
        - id_: integer Id of the auction

        Optional arguments:
        - size: integer (default: 50) Number of results to return
        - page: integer (default: 1) Page of results
        - sort: AuctionBidSort (default: HighBidDesc)
        """

        params = {
            "size": size,
            "page": page,
            "sort": sort.value,
        }

        if params["size"] == 50:
            del params["size"]
        if params["page"] == 1:
            del params["page"]
        if params["sort"] == AuctionBidSort.HIGH_BID_DESC.value:
            del params["sort"]

        params.update(kwargs.pop("params", {}))

        res = self.get(f"/v2/auctions/{id_}/bids", params=params, **kwargs)

        if res.status_code == 200:
            return AuctionBidsResult.from_value(res.json())

        msg = "Unknown status code"
        value = res.content

        if res.status_code == 400:
            msg = "Invalid Id supplied"
            value = ProblemDetails.from_value(res.json())

        elif res.status_code == 401:
            msg = "Client needs to be authorized first"
            value = res.json()

        elif res.status_code == 404:
            msg = "Auction bids not found"
            value = ProblemDetails.from_value(res.json())

        elif res.status_code == 500:
            msg = "Internal Server Error"
            value = res.json()

        raise APIError(res.status_code, msg, value, res)

    endpoints["get_bid_history"] = {
        "method": get_bid_history,
        "help": "Get the bid history for an auction\n\nGet a list of bids for a "
        "specific auction.",
        "required_params": [
            {
                "name": "id_",
                "type": int,
                "help": "Id of the auction",
            },
        ],
        "optional_params": [
            {
                "name": "size",
                "type": int,
                "help": "Number of results to return",
                "default": 50,
            },
            {
                "name": "page",
                "type": int,
                "help": "Page of results",
                "default": 1,
            },
            {
                "name": "sort",
                "type": AuctionBidSort,
                "help": None,
                "default": AuctionBidSort.HIGH_BID_DESC,
            },
        ],
        "return": {
            "type": AuctionBidsResult,
            "help": "Auction bids found",
        },
    }


    def get_auction_history(self, search_term: Optional[str]=None, size: int=50,
                            previous: Optional[str]=None,
                            next_: Optional[str]=None,
                            sort: HistorySort=HistorySort.UPDATED_DESC,
                            **kwargs: dict[str, Any]) -> HistorySearchItemList:
        # pylint: disable=too-many-arguments,too-many-positional-arguments
        """Get the history of Auctions participated in

        Get a list of Auctions participated in

        Optional arguments:
        - search_term: string (default: None) Get historical auction records
          matching a search term
        - size: integer (default: 50) Number of results to return
        - previous: string (default: None) Token used for paging to the
          previous set of results
        - next_: string (default: None) Token used for paging to the next set
          of results
        - sort: HistorySort (default: UpdatedDesc)
        """

        params = {
            "searchTerm": search_term,
            "size": size,
            "previous": previous,
            "next": next_,
            "sort": sort.value,
        }

        if params["searchTerm"] is None:
            del params["searchTerm"]
        if params["size"] == 50:
            del params["size"]
        if params["previous"] is None:
            del params["previous"]
        if params["next"] is None:
            del params["next"]
        if params["sort"] == HistorySort.UPDATED_DESC.value:
            del params["sort"]

        params.update(kwargs.pop("params", {}))

        res = self.get("/v2/history/auctions", params=params, **kwargs)

        if res.status_code == 200:
            return HistorySearchItemList.from_value(res.json())

        msg = "Unknown status code"
        value = res.content

        if res.status_code == 400:
            msg = "Invalid filters supplied"
            value = ProblemDetails.from_value(res.json())

        elif res.status_code == 401:
            msg = "Client needs to be authorized first"
            value = res.json()

        elif res.status_code == 404:
            msg = "No auctions matching filter criteria"
            value = ProblemDetails.from_value(res.json())

        elif res.status_code == 500:
            msg = "Internal Server Error"
            value = res.json()

        raise APIError(res.status_code, msg, value, res)

    endpoints["get_auction_history"] = {
        "method": get_auction_history,
        "help": "Get the history of Auctions participated in\n\nGet a list of "
        "Auctions participated in",
        "required_params": [],
        "optional_params": [
            {
                "name": "search_term",
                "type": Optional[str],
                "help": "Get historical auction records matching a search term",
                "default": None,
            },
            {
                "name": "size",
                "type": int,
                "help": "Number of results to return",
                "default": 50,
            },
            {
                "name": "previous",
                "type": Optional[str],
                "help": "Token used for paging to the previous set of results",
                "default": None,
            },
            {
                "name": "next_",
                "type": Optional[str],
                "help": "Token used for paging to the next set of results",
                "default": None,
            },
            {
                "name": "sort",
                "type": HistorySort,
                "help": None,
                "default": HistorySort.UPDATED_DESC,
            },
        ],
        "return": {
            "type": HistorySearchItemList,
            "help": "Records found",
        },
    }


    def get_backorder_history(self, search_term: Optional[str]=None,
                              size: int=50, previous: Optional[str]=None,
                              next_: Optional[str]=None,
                              sort: HistorySort=HistorySort.UPDATED_DESC,
                              **kwargs: dict[str, Any]) -> HistorySearchItemList:
        # pylint: disable=too-many-arguments,too-many-positional-arguments
        """Get the history of Backorders participated in

        Get a list of Backorders participated in

        Optional arguments:
        - search_term: string (default: None) Get historical backorder records
          matching a search term
        - size: integer (default: 50) Number of results to return
        - previous: string (default: None) Token used for paging to the
          previous set of results
        - next_: string (default: None) Token used for paging to the next set
          of results
        - sort: HistorySort (default: UpdatedDesc)
        """

        params = {
            "searchTerm": search_term,
            "size": size,
            "previous": previous,
            "next": next_,
            "sort": sort.value,
        }

        if params["searchTerm"] is None:
            del params["searchTerm"]
        if params["size"] == 50:
            del params["size"]
        if params["previous"] is None:
            del params["previous"]
        if params["next"] is None:
            del params["next"]
        if params["sort"] == HistorySort.UPDATED_DESC.value:
            del params["sort"]

        params.update(kwargs.pop("params", {}))

        res = self.get("/v2/history/backorders", params=params, **kwargs)

        if res.status_code == 200:
            return HistorySearchItemList.from_value(res.json())

        msg = "Unknown status code"
        value = res.content

        if res.status_code == 400:
            msg = "Invalid filters supplied"
            value = ProblemDetails.from_value(res.json())

        elif res.status_code == 401:
            msg = "Client needs to be authorized first"
            value = res.json()

        elif res.status_code == 404:
            msg = "No backorders matching filter criteria"
            value = ProblemDetails.from_value(res.json())

        elif res.status_code == 500:
            msg = "Internal Server Error"
            value = res.json()

        raise APIError(res.status_code, msg, value, res)

    endpoints["get_backorder_history"] = {
        "method": get_backorder_history,
        "help": "Get the history of Backorders participated in\n\nGet a list of "
        "Backorders participated in",
        "required_params": [],
        "optional_params": [
            {
                "name": "search_term",
                "type": Optional[str],
                "help": "Get historical backorder records matching a search "
                        "term",
                "default": None,
            },
            {
                "name": "size",
                "type": int,
                "help": "Number of results to return",
                "default": 50,
            },
            {
                "name": "previous",
                "type": Optional[str],
                "help": "Token used for paging to the previous set of results",
                "default": None,
            },
            {
                "name": "next_",
                "type": Optional[str],
                "help": "Token used for paging to the next set of results",
                "default": None,
            },
            {
                "name": "sort",
                "type": HistorySort,
                "help": None,
                "default": HistorySort.UPDATED_DESC,
            },
        ],
        "return": {
            "type": HistorySearchItemList,
            "help": "Records found",
        },
    }



class AuthBearer(requests.auth.AuthBase):
    def __init__(self, token=None):
        self.token = token

    def __call__(self, req):
        token = self.token
        if token is None:
            return req

        auth = f"Bearer {token}"
        if "Authorization" in req.headers:
            if req.headers["Authorization"] != auth:
                logging.info("Authorization header already set, but different", file=sys.stderr)
            return req

        req.headers["Authorization"] = auth
        return req



class DropCatch(DropCatchRaw):
    """A slightly higher-level and more pythonic API than DropCatchRaw.
    It tries to re-authenticate using the clientid and clientsecret whenever
    the server returns a 401 error.
    It also returns an iterable whenever the server returns a paginated result."""

    endpoints = deepcopy(DropCatchRaw.endpoints)

    @staticmethod
    def _rm_next_prev(ep):
        """Takes an endpoint description and removes the optional parameters
        next and prev. They're not needed when the new method returns an
        iterator."""
        optparams = []
        for p in ep["optional_params"]:
            if p["name"] not in ("next_", "previous"):
                optparams.append(p)
        ep["optional_params"] = optparams

    def __init__(self, clientid: str, clientsecret: str, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._creds = GetToken(clientid, clientsecret)
        self._auth = AuthBearer()

        self._session.auth = self._auth

    @property
    def auth_token(self) -> Optional[str]:
        """Returns the last auth token used for this session."""
        return self._auth.token

    @auth_token.setter
    def auth_token(self, token: str) -> None:
        """Set the auth token to use for this session."""
        self._auth.token = token

    def request(self, *args: list, **kwargs: dict[str, Any]) -> requests.Response:
        """Wrapper around DropCatchRaw.request that retries to reauthenticate
        itself in case of 401 error."""

        res = super().request(*args, **kwargs)
        if res.status_code != 401:
            return res

        logging.debug("Got a 401 error: %r", res.text)
        logging.debug("Trying to authenticate")
        try:
            auth_res = self.authorize(self._creds)
        except APIError as e:
            # Return the original error if we couldn't authenticate
            logging.error("Couldn't authenticate: %r", e)
            return res

        self._auth.token = auth_res.token
        return super().request(*args, **kwargs)


    def get_auctions_iter(self, *args, **kwargs):
        """Wrapper for DropCatchRaw.get_auctions() but returns an iterable
        object."""

        res = self.get_auctions(*args, **kwargs)
        fun = self.get_auctions
        return DropCatchIterable(res, fun, args, kwargs)

    endpoints["get_auctions_iter"] = deepcopy(endpoints["get_auctions"])
    endpoints["get_auctions_iter"]["method"] = get_auctions_iter
    _rm_next_prev(endpoints["get_auctions_iter"])


    def get_auction_history_iter(self, *args, **kwargs):
        """Wrapper for DropCatchRaw.get_auction_history() but returns an
        iterable object."""

        res = self.get_auction_history(*args, **kwargs)
        fun = self.get_auction_history
        return DropCatchIterable(res, fun, args, kwargs)

    endpoints["get_auction_history_iter"] = deepcopy(endpoints["get_auction_history"])
    endpoints["get_auction_history_iter"]["method"] = get_auction_history_iter
    _rm_next_prev(endpoints["get_auction_history_iter"])


    def get_backorder_history_iter(self, *args, **kwargs):
        """Wrapper for DropCatchRaw.get_backorder_history() but returns an
        iterable object."""

        res = self.get_backorder_history(*args, **kwargs)
        fun = self.get_backorder_history
        return DropCatchIterable(res, fun, args, kwargs)

    endpoints["get_backorder_history_iter"] = deepcopy(endpoints["get_backorder_history"])
    endpoints["get_backorder_history_iter"]["method"] = get_backorder_history_iter
    _rm_next_prev(endpoints["get_backorder_history_iter"])
