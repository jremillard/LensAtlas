# Projection zoom lens, 15 elements, 23.26 to 39.43 mm

- lens: US8573788B2/example-3
- source: US8573788B2
- example: Example 3, in text.md
- type: projection lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 23.26 to 39.43
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Canon from the patent "Image projecting apparatus having an optical
element shiftable in a direction having a component perpendicular to an optical axis". It has 15
elements with 2 aspheric surfaces. The focal length is 23.26 to 39.43 mm. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- F-number: not given in the text. No expected value depends on it. Use F/2.5 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d10 | d12 | d14 | d17 | d25 | d31 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 23.26 | not given | not given | 3.33 | 37.81 | 14.13 | 34.33 | 3 | 0.51 | 7.191302 |
| 2 | 29.77 | not given | not given | 3.33 | 6.56 | 29.55 | 30.21 | 11.08 | 12.37 | 7.042736 |
| 3 | 39.43 | not given | not given | 3.33 | 2.71 | 5 | 38.65 | 12.2 | 31.2 | 6.748385 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.733 | 5.3 | 1.8061 / 33.3 |  |
| 2 | 22.959 | 8.14 | air |  |
| 3 | 141.228 | 3.65 | 1.58313 / 59.4 | asphere |
| 4 | 30.634 | 14.8 | air | asphere |
| 5 | -28.975 | 1.75 | 1.497 / 81.5 |  |
| 6 | -100.843 | 0.54 | air |  |
| 7 | -242.747 | 3.4 | 1.80518 / 25.4 |  |
| 8 | -71.436 | d8 | air |  |
| 9 | -147.725 | 3.7 | 1.8061 / 33.3 |  |
| 10 | -63.523 | d10 | air |  |
| 11 | 106.121 | 2.8 | 1.48749 / 70.2 |  |
| 12 | 695.425 | d12 | air |  |
| 13 | 71.148 | 3.6 | 1.83481 / 42.7 |  |
| 14 | 437.97 | d14 | air |  |
| 15 | 82.379 | 3 | 1.497 / 81.5 |  |
| 16 | -326.102 | 1.26 | air |  |
| 17 | infinity | d17 | air | stop |
| 18 | -92.508 | 1.25 | 1.80518 / 25.4 |  |
| 19 | 26.201 | 7.35 | 1.48749 / 70.2 |  |
| 20 | -40.587 | 2.06 | air |  |
| 21 | -26.971 | 1.4 | 1.83481 / 42.7 |  |
| 22 | 89.874 | 6.6 | 1.51633 / 64.1 |  |
| 23 | -36.904 | 0.51 | air |  |
| 24 | 110.525 | 8.8 | 1.497 / 81.5 |  |
| 25 | -35.376 | d25 | air |  |
| 26 | 155.701 | 6 | 1.8081 / 22.7 |  |
| 27 | -50.379 | 1.8 | 1.834 / 37.2 |  |
| 28 | -212.697 | 3.1 | air |  |
| 29 | infinity | 44.02 | 1.51633 / 64.1 | plane plate |
| 30 | infinity | 21 | 1.80518 / 25.4 | plane plate |
| 31 | infinity | d31 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 8.19E-06 | -3E-08 | 8.12E-11 | -1.21E-13 | 6.36E-17 |
| 4 | 0 | -1.17E-06 | -4.29E-08 | 9.41E-11 | -1.62E-13 | 5.21E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 23.26 | mm | 0.093 | printed | Table 2 |
| f_2 | focal length | position 2 | 29.77 | mm | 0.119 | printed | Table 2 |
| f_3 | focal length | position 3 | 39.43 | mm | 0.158 | printed | Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The display distance is not printed, the paraxial image distance is used.
- Stop: the text does not mark it for this example. Surface 17 is the only plane surface in air, and
  in the other example the stop is a surface of this kind. With the stop there the traced picture is
  sharp at every position.
- The table was read by an AI from the text of the patent and traced before it was taken.
