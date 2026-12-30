# Lithography lens for 365 nm, NA 0.52, embodiment 1

- lens: US6600550B1/embodiment-1
- source: US6600550B1
- example: Table 1, in text.md
- type: lithography, lenses
- elements: 30
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.52
- wavelength_um: 0.365
- reading: AI

## Description

A reduction lens for steppers with the i line of mercury (365 nm), by Nikon, from the patent
"Exposure apparatus, a photolithography method, and a device manufactured by the same".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 365 nm, the wavelength of the lens.

## System

- Object at a distance of 109.413 from surface 1.
- Stop: surface 39.
- Numerical aperture at the object 0.13.
- Field: image heights up to 21.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 791.172 | 22.5 | 1.61265 |  |
| 2 | 273.34 | 2.002 | air |  |
| 3 | 281.205 | 39.197 | 1.46393 |  |
| 4 | -573.625 | 1 | air |  |
| 5 | 408.697 | 29.644 | 1.46393 |  |
| 6 | -1006.144 | 1 | air |  |
| 7 | 256.563 | 31.008 | 1.61548 |  |
| 8 | 353422.707 | 1 | air |  |
| 9 | 229.781 | 22 | 1.61548 |  |
| 10 | 126.728 | 20.093 | air |  |
| 11 | 427.536 | 16.97 | 1.61548 |  |
| 12 | 2267.8 | 1 | air |  |
| 13 | 1593.511 | 15 | 1.46393 |  |
| 14 | 132.558 | 19.701 | air |  |
| 15 | -2800.719 | 15 | 1.46393 |  |
| 16 | 175.474 | 23.961 | air |  |
| 17 | -206.113 | 21.55 | 1.46393 |  |
| 18 | 448.714 | 30.024 | air |  |
| 19 | -125.627 | 15.558 | 1.61265 |  |
| 20 | -1175.913 | 1.021 | air |  |
| 21 | -30644.154 | 43.644 | 1.46393 |  |
| 22 | -162.388 | 1 | air |  |
| 23 | -485.437 | 28.225 | 1.61548 |  |
| 24 | -224.099 | 1 | air |  |
| 25 | -52602.941 | 27.218 | 1.61548 |  |
| 26 | -430.357 | 1 | air |  |
| 27 | 590.071 | 26.973 | 1.61548 |  |
| 28 | -1690.697 | 1 | air |  |
| 29 | 193.801 | 40.14 | 1.61548 |  |
| 30 | 947.195 | 1.011 | air |  |
| 31 | 195.275 | 27.215 | 1.46393 |  |
| 32 | 415.942 | 4.998 | air |  |
| 33 | 630.902 | 20.876 | 1.61548 |  |
| 34 | 117.985 | 32.235 | air |  |
| 35 | -413.023 | 16.361 | 1.61265 |  |
| 36 | 225 | 31.048 | air |  |
| 37 | -142.68 | 15.191 | 1.61265 |  |
| 38 | -1025.728 | 46.006 | air |  |
| 39 | infinity | 23.378 | air | stop |
| 40 | -572.302 | 29.649 | 1.46393 |  |
| 41 | -211.448 | 1.002 | air |  |
| 42 | 2551.876 | 32.925 | 1.46393 |  |
| 43 | -322.186 | 1 | air |  |
| 44 | 455.025 | 37.078 | 1.61548 |  |
| 45 | -625.089 | 10.526 | air |  |
| 46 | -346.114 | 21 | 1.61265 |  |
| 47 | -892.299 | 3.534 | air |  |
| 48 | 340.241 | 42.451 | 1.46393 |  |
| 49 | -739.127 | 1 | air |  |
| 50 | 223.537 | 31.457 | 1.46393 |  |
| 51 | 687.322 | 1 | air |  |
| 52 | 161.128 | 34.948 | 1.46393 |  |
| 53 | 539.668 | 7.139 | air |  |
| 54 | 2184.705 | 17 | 1.61265 |  |
| 55 | 114.581 | 7.667 | air |  |
| 56 | 143.093 | 44.064 | 1.46393 |  |
| 57 | infinity | 11.847 | air |  |
| 58 | 907.505 | 30.94 | 1.47458 |  |
| 59 | 106.724 | 3.066 | air |  |
| 60 | 77.523 | 26.699 | 1.46393 |  |
| 61 | 1684.716 | 26.848 | air |  |

The number in the material column is the index at 365 nm.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.52. The one at the object is
  calculated with the magnification.
- Field: the image field has a diameter of 42 mm.
- With NA 0.52 the path difference on the axis is 0.0077 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
