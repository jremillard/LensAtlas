# Relay lens of a lithography illuminator for 157 nm, twice larger

- lens: US6597511B2/table-1
- source: US6597511B2
- example: Table 1, in text.md
- type: lithography, lenses
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 2.0
- numerical_aperture: 0.15
- wavelength_um: 0.15763
- reading: AI

## Description

A lens that puts a sharp picture of a field stop on the mask of a wafer scanner, twice larger, with
ultraviolet light of 157 nm, by Carl Zeiss, from the patent "Microlithographic illuminating system
and microlithographic projection exposure arrangement incorporating said system". All lenses are of
calcium fluoride.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index of calcium fluoride at 157.63 nm is not printed. 1.55841 is used, the value that other
  patents of the maker print. With it the printed magnification and image distance follow.

## System

- Object at a distance of 44.1466 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.3.
- Field: image heights up to 57.7.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -46.2216 | 49.9488 | 1.558410 |  |
| 2 | -82.3304 | 0.5706 | air |  |
| 3 | -166.6123 | 17.5396 | 1.558410 |  |
| 4 | -116.4438 | 0.5545 | air |  |
| 5 | -699.5416 | 19.822 | 1.558410 |  |
| 6 | -200.1951 | 0.8749 | air |  |
| 7 | 309.4913 | 23.5149 | 1.558410 |  |
| 8 | -1273.1979 | 57.3418 | air |  |
| 9 | 104.5163 | 39.8319 | 1.558410 |  |
| 10 | 80.0414 | 163.4516 | air |  |
| 11 | -205.4711 | 39.9773 | 1.558410 |  |
| 12 | -152.3686 | 187.0236 | air |  |
| 13 | 409.6726 | 20.2073 | 1.558410 |  |
| 14 | 293.7478 | 49.9905 | air |  |
| 15 | 572.9306 | 32.3789 | 1.558410 |  |
| 16 | -897.2471 | 18.3879 | air |  |
| 17 | 334.4892 | 45.8774 | 1.558410 |  |
| 18 | 36393.5512 | 357.6868 | air |  |
| 19 | infinity | 1 | 1.558410 |  |
| 20 | infinity | 30.23891 | air |  |

The number in the material column is the index at 157.6 nm.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 2 |  | 0.008 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.15. The one at the object is
  calculated with the magnification.
- Field: 57.7 mm is the radius on the mask.
- The last plane plate stands for the correcting element of table 2, which is no rotationally
  symmetric surface and is not in the table.
- Last thickness: the patent prints 30. The paraxial image of the table lies at 30.239, and the last
  thickness is that.
- With NA 0.15 the path difference on the axis is 6.1 wavelengths. The picture only has to be sharp
  to 0.3 mm, says the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
