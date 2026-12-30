# Zoom lens, 13 elements, 18.401 to 52.001 mm, f/3.53 to 5.62

- lens: US10663704B2/table-3
- source: US10663704B2
- example: Table 3, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.401 to 52.001
- f_number: 3.53 to 5.62
- half_field_deg: 38.36 to 14.11
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, imaging device and method for
manufacturing the zoom lens". It has 13 elements and 2 aspheric surfaces. The focal length is 18.401
to 52.001 mm at f/3.53 to 5.62, with a half field of 38.36 to 14.11 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 17.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 18.40085 | 3.53 | 38.36 | 0.28473 | 3.1228 | 14.83468 | 10.461973 |
| 2 | 31.99789 | not given | not given | 5.43545 | 2.74904 | 5.40185 | 16.2365 |
| 3 | 52.00054 | 5.62 | 14.11 | 26.08863 | 4.64651 | 1.15494 | 18.161435 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.2502 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | 26.7321 | 9 | 1.755 / 52.34 | element 2 |
| 3 | 70.874 | d3 | air |  |
| 4 | 30.2911 | 1 | 1.90366 / 31.31 | element 3 |
| 5 | 12.6889 | 6 | air |  |
| 6 | 35.9312 | 1 | 1.8042 / 46.51 | element 4 |
| 7 | 17.189 | 1 | air |  |
| 8 | 16.2094 | 4 | 1.92286 / 20.88 | element 5 |
| 9 | 59.1857 | d9 | air |  |
| 10 | -45.6003 | 1 | 1.8061 / 33.27 | element 6 |
| 11 | 98.5667 | d11 | air |  |
| 12 | 53.9062 | 1 | 1.8042 / 46.51 | element 7 |
| 13 | -107.1675 | 0.7 | air |  |
| 14 | 9.1711 | 2.6 | 1.755 / 52.34 | element 8 |
| 15 | -24.2257 | 0.6 | 1.84666 / 23.78 | element 9 |
| 16 | 41.568 | 1 | air |  |
| 17 | infinity | 1.8944 | air | stop |
| 18 | 199.8522 | 1 | 1.5168 / 63.88 | element 10, asphere |
| 19 | -100 | 1 | air | asphere |
| 20 | -27.5815 | 3.9125 | 1.51823 / 58.82 | element 11 |
| 21 | -3.8056 | 1 | 1.816 / 46.59 | element 12 |
| 22 | 114.5395 | 0.1 | air |  |
| 23 | 36.4834 | 2.3 | 1.64769 / 33.73 | element 13 |
| 24 | -48.3556 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 18 | 84.1749 | 6.74722E-04 | 2.72415E-05 | -1.81387E-09 | -2.78024E-07 |
| 19 | 0 | 4.93035E-04 | 5.50621E-05 | -3.63208E-06 | -3.05333E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.40085 | mm | 0.0736 | printed | lens table of Table 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 10.46191 | mm | 0.0418 | printed | lens table of Table 3 in text.md |
| ih_1 | image height of the chief ray, magnitude | 38.36 deg, position 1 | 14.25 | mm | 0.285 | printed | lens table of Table 3 in text.md |
| f_2 | focal length | position 2 | 31.99789 | mm | 0.128 | printed | lens table of Table 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 16.23636 | mm | 0.0649 | printed | lens table of Table 3 in text.md |
| f_3 | focal length | position 3 | 52.00054 | mm | 0.208 | printed | lens table of Table 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 18.16125 | mm | 0.0726 | printed | lens table of Table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
