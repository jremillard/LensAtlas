# Lithography lens for 365 nm, NA 0.3, 1/2.5, embodiment 1

- lens: US6084723A/embodiment-1
- source: US6084723A
- example: Table 1, in text.md
- type: lithography, lenses
- elements: 28
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.4
- numerical_aperture: 0.3
- wavelength_um: 0.365
- reading: AI

## Description

A reduction lens for steppers with the i line of mercury (365 nm) and a large image field, by Nikon,
from the patent "Exposure apparatus".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 365 nm, the wavelength of the lens.

## System

- Object at a distance of 68.278 from surface 1.
- Stop: surface 35.
- Numerical aperture at the object 0.12.
- Field: image heights up to 25.95.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 412.4222 | 29.607 | 1.53627 |  |
| 2 | -194.9125 | 5.422 | air |  |
| 3 | -162.8459 | 12.5 | 1.66638 |  |
| 4 | 267.2084 | 2.921 | air |  |
| 5 | 271.8309 | 34.952 | 1.53627 |  |
| 6 | -213.4911 | 0.987 | air |  |
| 7 | 266.2656 | 26.766 | 1.53627 |  |
| 8 | -468.7409 | 4.375 | air |  |
| 9 | 270.4805 | 18.099 | 1.53627 |  |
| 10 | 135.8598 | 16.655 | air |  |
| 11 | 937.875 | 16.667 | 1.53627 |  |
| 12 | -4807.94 | 0.833 | air |  |
| 13 | 234.5026 | 23.371 | 1.53627 |  |
| 14 | 111.3855 | 24.221 | air |  |
| 15 | -175 | 12.5 | 1.53627 |  |
| 16 | 267.3503 | 62.757 | air |  |
| 17 | -194.6379 | 16.307 | 1.66638 |  |
| 18 | -261.811 | 16.666 | air |  |
| 19 | -169.1972 | 29.165 | 1.53627 |  |
| 20 | -166.7514 | 0.833 | air |  |
| 21 | -3759.37 | 20.038 | 1.53627 |  |
| 22 | -345.5933 | 0.833 | air |  |
| 23 | 996.1417 | 26.307 | 1.53627 |  |
| 24 | -276.466 | 0.833 | air |  |
| 25 | 191.6667 | 28.348 | 1.53627 |  |
| 26 | -2773.83 | 0.833 | air |  |
| 27 | 213.331 | 18.065 | 1.53627 |  |
| 28 | 570.8902 | 0.833 | air |  |
| 29 | 171.5888 | 18.299 | 1.53627 |  |
| 30 | 230.1838 | 17.084 | air |  |
| 31 | -1808.22 | 24.761 | 1.53627 |  |
| 32 | 85.0461 | 14.955 | air |  |
| 33 | -242.2847 | 12.5 | 1.66638 |  |
| 34 | 227.9011 | 13.36 | air |  |
| 35 | infinity | 10.891 | air | stop |
| 36 | -117.1621 | 12.5 | 1.66638 |  |
| 37 | -846.9536 | 12.5 | air |  |
| 38 | -264.5842 | 20.833 | 1.53627 |  |
| 39 | -152.1755 | 13.063 | air |  |
| 40 | -2730.03 | 27.827 | 1.53627 |  |
| 41 | -200.3783 | 1.246 | air |  |
| 42 | 363.0091 | 23.528 | 1.53627 |  |
| 43 | -409.7989 | 0.833 | air |  |
| 44 | 191.3014 | 28.174 | 1.53627 |  |
| 45 | -801.743 | 7.18 | air |  |
| 46 | -346.4386 | 12.5 | 1.66638 |  |
| 47 | 218.5468 | 3.51 | air |  |
| 48 | 229.2437 | 19.004 | 1.53627 |  |
| 49 | 1794.8 | 0.833 | air |  |
| 50 | 203.1685 | 27.146 | 1.53627 |  |
| 51 | -500 | 83.333 | air |  |
| 52 | 333.297 | 12.5 | 1.53627 |  |
| 53 | -1423.25 | 6.96 | air |  |
| 54 | -153.2454 | 12.5 | 1.53627 |  |
| 55 | 96.292 | 0.833 | air |  |
| 56 | 66.7883 | 18.011 | 1.53627 |  |
| 57 | 450.42 | 23.366 | air |  |

The number in the material column is the index at 365 nm.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.4 |  | 0.0016 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.3. The one at the object is
  calculated with the magnification.
- Field: the image field has a diameter of 51.9 mm.
- Stop: the text puts it in the air gap after surface 34, without a distance. The table here has it
  13.36 mm behind that surface. This is calculated: there the chief ray of the edge of the field
  meets the axis, if it leaves parallel to the axis at the image.
- With NA 0.3 the path difference on the axis is 0.0094 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
