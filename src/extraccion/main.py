from extraccion import Extraccion

ext = Extraccion()

listings, reviews, calendar = ext.extraer_todo()

print(listings.shape)
print(reviews.shape)
print(calendar.shape)

#print(listings.head())