####1st way to use modules
import converter as cv
print(cv.mb_to_gb(2048))


####2nd way to use module
 
import converter
print(converter.mb_to_gb(3072)) 


####3rd way to use modules

from converter import mb_to_gb
print(mb_to_gb(1024))
