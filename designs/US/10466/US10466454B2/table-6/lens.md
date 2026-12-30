# Zoom lens, 11 elements, 18.741 to 52.082 mm, f/3.77 to 5.71

- lens: US10466454B2/table-6
- source: US10466454B2
- example: Table 6, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.741 to 52.082
- f_number: 3.77 to 5.71
- half_field_deg: 39.16 to 14.81
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom optical system, imaging device and method for
manufacturing the zoom optical system". It has 11 elements and 2 aspheric surfaces. The focal length
is 18.741 to 52.082 mm at f/3.77 to 5.71, with a half field of 39.16 to 14.81 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 18.741 | 3.77 | 39.16 | 1.546 | 13.592 | 3.099 | 18.020688 |
| 2 | 34.496 | not given | not given | 11.351 | 5.482 | 3.099 | 29.171334 |
| 3 | 52.082 | 5.71 | 14.81 | 25.19 | 2.5 | 3.099 | 35.05255 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.5681 | 1.6 | 1.84666 / 23.8 | element 1 |
| 2 | 37.0346 | 5.7211 | 1.6968 / 55.52 | element 2 |
| 3 | 353.3821 | d3 | air |  |
| 4 | 45 | 1.2492 | 1.804 / 46.6 | element 3, asphere |
| 5 | 12 | 4.6255 | air |  |
| 6 | -419.8499 | 1 | 1.804 / 46.6 | element 4 |
| 7 | 16.0327 | 2.2223 | air |  |
| 8 | 17.7685 | 3.0523 | 1.84666 / 23.8 | element 5 |
| 9 | 54.0639 | d9 | air |  |
| 10 | 30.8461 | 2.0203 | 1.6968 / 55.52 | element 6 |
| 11 | 1697.1702 | d11 | air |  |
| 12 | infinity | 0.5 | air | stop |
| 13 | 15.5855 | 3.7128 | 1.5168 / 63.88 | element 7 |
| 14 | -13.3636 | 1.0121 | 1.7552 / 27.57 | element 8 |
| 15 | -31.5468 | 4.5348 | air |  |
| 16 | 52.8796 | 1 | 1.95 / 29.37 | element 9 |
| 17 | 26.1372 | 4.8969 | air |  |
| 18 | 23.6866 | 2.7133 | 1.54072 / 46.97 | element 10 |
| 19 | -63.5925 | 1.9047 | air |  |
| 20 | -10.9032 | 1.5 | 1.804 / 46.6 | element 11 |
| 21 | -19.7349 | d21 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -5.2661E-06 | -3.6941E-08 | 1.1775E-10 | -9.9812E-14 |
| 21 | 0 | 2.9052E-05 | -1.1997E-08 | -6.9828E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.741 | mm | 0.075 | printed | lens table of Table 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 18.021 | mm | 0.0721 | printed | lens table of Table 6 in text.md |
| ih_1 | image height of the chief ray, magnitude | 39.16 deg, position 1 | 14.25 | mm | 0.285 | printed | lens table of Table 6 in text.md |
| f_2 | focal length | position 2 | 34.496 | mm | 0.138 | printed | lens table of Table 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 29.172 | mm | 0.117 | printed | lens table of Table 6 in text.md |
| f_3 | focal length | position 3 | 52.082 | mm | 0.208 | printed | lens table of Table 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 35.053 | mm | 0.14 | printed | lens table of Table 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
