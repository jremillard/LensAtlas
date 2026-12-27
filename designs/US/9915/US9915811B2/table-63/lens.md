# Zoom lens, 19 elements, 28.7 to 43.87 mm, f/4.6

- lens: US9915811B2/table-63
- source: US9915811B2
- example: Table 63, TABLE-US-00063 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.7 to 43.87
- f_number: 4.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH IMAGING COMPANY, LTD. from the patent "Zoom lens system having first, second,
and fourth lens groups which move during zooming". It has 19 elements and 2 aspheric surfaces. The
focal length is 28.7 to 43.87 mm at f/4.6. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d17 | d24 | d32 |
|---|---|---|---|---|---|---|---|
| 1 | 28.7 | 4.6 | not given | 22.07 | 4.47 | 26.778 | 65.855482 |
| 2 | 35 | 4.6 | not given | 13.879 | 8.004 | 15.481 | 74.808889 |
| 3 | 43.87 | 4.6 | not given | 7.038 | 11.297 | 5.82 | 87.853261 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.615 | 2.05 | 1.79952 / 42.2 | element 1 |
| 2 | 27.2 | 0.2 | 1.52972 / 42.7 | element 2 |
| 3 | 22.385 | 7.82 | air | asphere |
| 4 | 43.68 | 1.65 | 1.8044 / 39.6 | element 3 |
| 5 | 24.96 | 13.45 | air |  |
| 6 | -86.61 | 2.2 | 1.6779 / 55.3 | element 4 |
| 7 | 51.905 | 4.79 | air |  |
| 8 | 54.398 | 7.39 | 1.6668 / 33 | element 5 |
| 9 | -177.664 | d9 | air |  |
| 10 | 84.841 | 3.2 | 1.72151 / 29.2 | element 6 |
| 11 | 314.128 | 1.55 | air |  |
| 12 | 65.84 | 1.5 | 1.80518 / 25.4 | element 7 |
| 13 | 27.531 | 7.41 | 1.58144 / 40.7 | element 8 |
| 14 | -201.077 | 5.166 | air |  |
| 15 | 83.879 | 3.58 | 1.497 / 81.6 | element 9 |
| 16 | -148.056 | 1.72 | air |  |
| 17 | infinity | d17 | air | stop |
| 18 | -523.319 | 1.5 | 1.83481 / 42.7 | element 10 |
| 19 | 32.613 | 4.6 | 1.51742 / 52.4 | element 11 |
| 20 | -90.712 | 0.7 | air |  |
| 21 | -151.265 | 1.5 | 1.83481 / 42.7 | element 12 |
| 22 | 51.464 | 0.96 | air |  |
| 23 | 50.433 | 2.53 | 1.78472 / 25.7 | element 13 |
| 24 | 607.345 | d24 | air |  |
| 25 | 33.569 | 5.65 | 1.8 / 29.9 | element 14 |
| 26 | infinity | 1.5 | 1.801 / 35 | element 15 |
| 27 | 21.95 | 11.32 | 1.497 / 81.6 | element 16 |
| 28 | -78.126 | 0.81 | air |  |
| 29 | -2089.969 | 0.2 | 1.52972 / 42.7 | element 17, asphere |
| 30 | -2089.969 | 2.23 | 1.834 / 37.2 | element 18 |
| 31 | 31.062 | 8.5 | 1.497 / 81.6 | element 19 |
| 32 | -67.07 | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1 | 2.709E-06 | -1.514E-09 | -6.028E-13 | -3.34E-15 |
| 29 | 0 | -2.632E-06 | 4.566E-10 | 3.709E-13 | 2.249E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.7 | mm | 0.115 | printed | TABLE-US-00063 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 65.85 | mm | 0.263 | printed | TABLE-US-00063 or the text next to it |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | TABLE-US-00063 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 74.81 | mm | 0.299 | printed | TABLE-US-00063 or the text next to it |
| f_3 | focal length | position 3 | 43.87 | mm | 0.175 | printed | TABLE-US-00063 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 87.85 | mm | 0.351 | printed | TABLE-US-00063 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
