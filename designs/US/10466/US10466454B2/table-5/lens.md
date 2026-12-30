# Zoom lens, 11 elements, 18.503 to 53.5 mm, f/3.62 to 5.91

- lens: US10466454B2/table-5
- source: US10466454B2
- example: Table 5, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.503 to 53.5
- f_number: 3.62 to 5.91
- half_field_deg: 39.3 to 14.42
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom optical system, imaging device and method for
manufacturing the zoom optical system". It has 11 elements and one aspheric surface. The focal
length is 18.503 to 53.5 mm at f/3.62 to 5.91, with a half field of 39.3 to 14.42 degrees. The table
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
| 1 | 18.503 | 3.62 | 39.3 | 1 | 17.878 | 4.739 | 18.518576 |
| 2 | 34.953 | not given | not given | 9.986 | 6.525 | 4.739 | 30.304109 |
| 3 | 53.5 | 5.91 | 14.42 | 25.233 | 2.5 | 4.739 | 37.340467 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.1346 | 1.6 | 1.84666 / 23.8 | element 1 |
| 2 | 47.7461 | 4.468 | 1.6968 / 55.52 | element 2 |
| 3 | -2795.9453 | d3 | air |  |
| 4 | 86.1349 | 1.3 | 1.804 / 46.6 | element 3, asphere |
| 5 | 11.7958 | 6 | air |  |
| 6 | -86.9238 | 1 | 1.804 / 46.6 | element 4 |
| 7 | 38.6168 | 0.1 | air |  |
| 8 | 20.8772 | 3 | 1.84666 / 23.8 | element 5 |
| 9 | 111.9344 | d9 | air |  |
| 10 | 32.7034 | 2.2 | 1.6779 / 55.35 | element 6 |
| 11 | -64.0118 | d11 | air |  |
| 12 | infinity | 0.5 | air | stop |
| 13 | 9.719 | 3.1 | 1.58913 / 61.22 | element 7 |
| 14 | -45.7099 | 1.1044 | 1.95 / 29.37 | element 8 |
| 15 | 14.5899 | 5 | air |  |
| 16 | 30 | 1.5 | 1.90366 / 31.27 | element 9 |
| 17 | 200 | 3 | air |  |
| 18 | 296.9316 | 2.1 | 1.71999 / 50.27 | element 10 |
| 19 | -22.1475 | 1.6841 | air |  |
| 20 | -9.9417 | 1.1 | 1.804 / 46.6 | element 11 |
| 21 | -24.7454 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -1.68932E-06 | 3.45601E-09 | 3.25066E-11 | -1.38349E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.503 | mm | 0.074 | printed | lens table of Table 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 18.519 | mm | 0.0741 | printed | lens table of Table 5 in text.md |
| ih_1 | image height of the chief ray, magnitude | 39.3 deg, position 1 | 14.25 | mm | 0.285 | printed | lens table of Table 5 in text.md |
| f_2 | focal length | position 2 | 34.953 | mm | 0.14 | printed | lens table of Table 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 30.304 | mm | 0.121 | printed | lens table of Table 5 in text.md |
| f_3 | focal length | position 3 | 53.5 | mm | 0.214 | printed | lens table of Table 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 37.34 | mm | 0.149 | printed | lens table of Table 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
