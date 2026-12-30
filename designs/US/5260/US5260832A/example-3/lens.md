# Lithography lens for 436 nm, NA 0.1, example 3

- lens: US5260832A/example-3
- source: US5260832A
- example: Example 3, in text.md
- type: lithography, lenses
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 310.93
- magnification: 0.9999
- numerical_aperture: 0.1
- wavelength_um: 0.436
- reading: AI

## Description

A 1:1 lens for wafer steppers with light of 436 nm, by Olympus Optical, from the patent "Projection
lens system". Several kinds of glass are used.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 436 nm, the wavelength of the lens.

## System

- Object at a distance of 280.813 from surface 1.
- Stop: not given in the text. Use surface 7. No expected value depends on it.
- Numerical aperture at the object 0.09999.
- Field: image heights up to 88.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 292.62 | 18.811 | 1.57082 |  |
| 2 | -159.166 | 15 | 1.62364 |  |
| 3 | -1869.713 | 1.25 | air |  |
| 4 | 114.734 | 15 | 1.62364 |  |
| 5 | 81.531 | 19.319 | air |  |
| 6 | -89.379 | 28.913 | 1.61529 |  |
| 7 | -87.779 | 14.214 | air |  |
| 8 | -79.176 | 15 | 1.59953 |  |
| 9 | -87.304 | 21.379 | 1.52613 |  |
| 10 | -150.014 | 33.438 | air |  |
| 11 | 712.082 | 24.95 | 1.63619 |  |
| 12 | -289.529 | 1.946 | air |  |
| 13 | 321.409 | 31.266 | 1.61529 |  |
| 14 | -318.064 | 26.097 | air |  |
| 15 | 194.5 | 39.408 | 1.52613 |  |
| 16 | -161.67 | 15.251 | 1.66362 |  |
| 17 | 133.903 | 131.31 | air |  |
| 18 | -113.561 | 15 | 1.58406 |  |
| 19 | -175.912 | 35.716 | air |  |
| 20 | -122.171 | 15 | 1.71221 |  |
| 21 | -232.823 | 42.036 | air |  |
| 22 | 778.47 | 31.449 | 1.54529 |  |
| 23 | -356.749 | 1.25 | air |  |
| 24 | 1086.864 | 27.302 | 1.71221 |  |
| 25 | -450.133 | 1.25 | air |  |
| 26 | 489.065 | 30.751 | 1.71221 |  |
| 27 | -488.224 | 4.415 | air |  |
| 28 | -402.456 | 15 | 1.52613 |  |
| 29 | 486.544 | 19.965 | air |  |
| 30 | -461.652 | 12.5 | 1.52613 |  |
| 31 | infinity | 15 | air |  |

The number in the material column is the index at 436 nm.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 310.93 | mm | 1.24 | printed | table header |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text does not say where it is. It says that the image side is telecentric. With the stop
  at surface 7 the middle rays reach the image nearly straight, so that is the best guess.
- Aperture: the patent gives the numerical aperture at the image, 0.1. The one at the object is
  calculated with the magnification.
- Magnification: not printed in the table. It follows from the table and is used for the numerical
  aperture at the object.
- With NA 0.1 the path difference on the axis is 0.028 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
