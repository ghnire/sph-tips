from zope.interface import provider
from zope.schema.interfaces import IVocabularyFactory
from zope.schema.vocabulary import SimpleTerm
from zope.schema.vocabulary import SimpleVocabulary


@provider(IVocabularyFactory)
def categories_vocabulary(context):
    """Available categories for reusable SparkNet Tips."""

    categories = [
        ("denk", "Denk"),
        ("bescherm", "Bescherm"),
        ("meld", "Meld"),
    ]

    terms = [
        SimpleTerm(value=identifier, title=title)
        for identifier, title in categories
    ]

    return SimpleVocabulary(terms)
