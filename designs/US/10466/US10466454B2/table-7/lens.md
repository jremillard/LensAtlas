# Zoom lens, 10 elements, 18.724 to 52 mm, f/3.6 to 5.57

- lens: US10466454B2/table-7
- source: US10466454B2
- example: Table 7, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.724 to 52
- f_number: 3.6 to 5.57
- half_field_deg: 39.22 to 14.29
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom optical system, imaging device and method for
manufacturing the zoom optical system". It has 10 elements and 2 aspheric surfaces. The focal length
is 18.724 to 52 mm at f/3.6 to 5.57, with a half field of 39.22 to 14.29 degrees. The table gives 3
positions.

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

| position | focal length | F-number | half field (deg) | d3 | d9 | d15 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 18.724 | 3.6 | 39.22 | 1 | 13.907 | 8.71 | 3 | 18.037732 |
| 2 | 35.5 | not given | not given | 14.288 | 5.856 | 8.71 | 3 | 25.540942 |
| 3 | 52 | 5.57 | 14.29 | 20.264 | 2 | 8.71 | 3 | 32.067701 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.2376 | 1.6 | 1.84666 / 23.8 | element 1 |
| 2 | 38.1514 | 6.3571 | 1.618 / 63.34 | element 2 |
| 3 | -369.5355 | d3 | air |  |
| 4 | 37.0679 | 1.2789 | 1.755 / 52.34 | element 3, asphere |
| 5 | 11 | 5.1524 | air |  |
| 6 | -55.1564 | 1 | 1.804 / 46.6 | element 4 |
| 7 | 24.6508 | 0.5019 | air |  |
| 8 | 17.1923 | 3.0456 | 1.84666 / 23.8 | element 5 |
| 9 | 55.8429 | d9 | air |  |
| 10 | -147.8871 | 1.8235 | 1.58313 / 59.42 | element 6 |
| 11 | -38.8546 | 0.966 | air |  |
| 12 | infinity | 0.4673 | air | stop |
| 13 | 13.2618 | 3.3759 | 1.603 / 65.44 | element 7 |
| 14 | -18.1264 | 1.0943 | 1.95 / 29.37 | element 8 |
| 15 | -141.8073 | d15 | air |  |
| 16 | 32.4435 | 1.9144 | 1.7725 / 49.62 | element 9 |
| 17 | -28.4962 | d17 | air | asphere |
| 18 | -19.123 | 1.1 | 1.816 / 46.59 | element 10 |
| 19 | 55.1349 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -2.5325E-05 | -1.0361E-07 | 7.1739E-10 | -2.1249E-12 |
| 17 | 0 | 7.385E-05 | 4.2773E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.724 | mm | 0.0749 | printed | lens table of Table 7 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 18.038 | mm | 0.0722 | printed | lens table of Table 7 in text.md |
| ih_1 | image height of the chief ray, magnitude | 39.22 deg, position 1 | 14.25 | mm | 0.285 | printed | lens table of Table 7 in text.md |
| f_2 | focal length | position 2 | 35.5 | mm | 0.142 | printed | lens table of Table 7 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 25.541 | mm | 0.102 | printed | lens table of Table 7 in text.md |
| f_3 | focal length | position 3 | 52 | mm | 0.208 | printed | lens table of Table 7 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 32.068 | mm | 0.128 | printed | lens table of Table 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
