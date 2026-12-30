# Lithography lens for 365 nm, NA 0.55, example 5

- lens: US5260832A/example-5
- source: US5260832A
- example: Example 5, in text.md
- type: lithography, lenses
- elements: 21
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 125.51
- magnification: 0.2
- numerical_aperture: 0.55
- wavelength_um: 0.365
- reading: AI

## Description

A reduction lens for wafer steppers with light of 365 nm, by Olympus Optical, from the patent
"Projection lens system". Several kinds of glass are used.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 365 nm, the wavelength of the lens.

## System

- Object at a distance of 209.791 from surface 1.
- Stop: not given in the text. Use surface 28. No expected value depends on it.
- Numerical aperture at the object 0.11.
- Field: image heights up to 17.8.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -160.871 | 12.5 | 1.53577 |  |
| 2 | -3042.237 | 37.543 | 1.68816 |  |
| 3 | -276.972 | 1.25 | air |  |
| 4 | 924.249 | 26.108 | 1.70826 |  |
| 5 | -517.336 | 1.25 | air |  |
| 6 | 360.906 | 27.247 | 1.70826 |  |
| 7 | -1284.981 | 1.25 | air |  |
| 8 | 291.736 | 51.175 | 1.64177 |  |
| 9 | -123.66 | 22.935 | 1.64035 |  |
| 10 | 75.015 | 31.102 | air |  |
| 11 | -136.141 | 12.5 | 1.53577 |  |
| 12 | 198.932 | 1.25 | air |  |
| 13 | 156.713 | 75.896 | 1.69377 |  |
| 14 | -135.199 | 4.396 | air |  |
| 15 | -108.356 | 12.5 | 1.55881 |  |
| 16 | 174.685 | 33.885 | air |  |
| 17 | -80.542 | 12.5 | 1.66640 |  |
| 18 | 1057.599 | 43.876 | 1.53577 |  |
| 19 | -136.636 | 1.25 | air |  |
| 20 | -350.875 | 26.069 | 1.65599 |  |
| 21 | -195.286 | 1.25 | air |  |
| 22 | 1984.422 | 38.999 | 1.60189 |  |
| 23 | -258.154 | 1.25 | air |  |
| 24 | 361.244 | 34.469 | 1.67717 |  |
| 25 | -1057.393 | 1.25 | air |  |
| 26 | 196.491 | 35.213 | 1.60763 |  |
| 27 | 1206.64 | 1.25 | air |  |
| 28 | 137.471 | 54.194 | 1.53577 |  |
| 29 | -609.635 | 12.5 | 1.67508 |  |
| 30 | 90.424 | 18.571 | air |  |
| 31 | 11044.575 | 12.5 | 1.66640 |  |
| 32 | 98.328 | 12.241 | air |  |
| 33 | 592.755 | 17.335 | 1.70826 |  |
| 34 | -435.824 | 1.25 | air |  |
| 35 | 95.932 | 73.213 | 1.62930 |  |
| 36 | 124.19 | 1.25 | air |  |
| 37 | 58.297 | 21.991 | 1.57066 |  |
| 38 | infinity | 15 | air |  |

The number in the material column is the index at 365 nm.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 125.51 | mm | 0.502 | printed | table header |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text does not say where it is. It says that the image side is telecentric. With the stop
  at surface 28 the middle rays reach the image nearly straight, so that is the best guess.
- Aperture: the patent gives the numerical aperture at the image, 0.55. The one at the object is
  calculated with the magnification.
- Magnification: not printed in the table. It follows from the table and is used for the numerical
  aperture at the object.
- With NA 0.55 the path difference on the axis is 0.12 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
