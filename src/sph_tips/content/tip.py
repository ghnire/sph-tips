from plone import schema
from plone.dexterity.content import Item
from plone.supermodel import model
from zope.interface import implementer


class ITip(model.Schema):
    """Schema for a reusable SparkNet Tip."""

    category = schema.Choice(
        title="Category",
        description="Category used to select the corresponding icon.",
        vocabulary="sph_tips.categories",
        required=False,
    )


@implementer(ITip)
class Tip(Item):
    """Reusable Tip content object."""
