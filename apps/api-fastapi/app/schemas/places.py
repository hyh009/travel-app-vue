from pydantic import BaseModel, Field


class PlacesQuery(BaseModel):
    sw_lat: float = Field(alias="swLat", ge=-90, le=90)
    sw_lng: float = Field(alias="swLng", ge=-180, le=180)
    ne_lat: float = Field(alias="neLat", ge=-90, le=90)
    ne_lng: float = Field(alias="neLng", ge=-180, le=180)


class PlaceSummary(BaseModel):
    id: str
    name: str
    city: str
    town: str
    lat: float
    lng: float
    is_free: bool | None = Field(alias="isFree")
    is_favorite: bool = Field(alias="isFavorite")


class PlacesResponse(BaseModel):
    places: list[PlaceSummary]
    total: int
