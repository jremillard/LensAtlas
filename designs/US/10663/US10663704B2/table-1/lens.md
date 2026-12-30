# Zoom lens, 12 elements, 18.4 to 52 mm, f/3.66 to 6

- lens: US10663704B2/table-1
- source: US10663704B2
- example: Table 1, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.4 to 52
- f_number: 3.66 to 6
- half_field_deg: 40.37 to 15.08
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, imaging device and method for
manufacturing the zoom lens". It has 12 elements and one aspheric surface. The focal length is 18.4
to 52 mm at f/3.66 to 6, with a half field of 40.37 to 15.08 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 18.40007 | 3.66 | 40.37 | 0.79731 | 4.43546 | 15.72774 | 14.76587 |
| 2 | 31.99983 | not given | not given | 5.94803 | 4.0617 | 6.29491 | 24.109008 |
| 3 | 52.00012 | 6 | 15.08 | 26.60122 | 5.95917 | 2.048 | 26.720597 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.8295 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | 31.763 | 10 | 1.755 / 52.34 | element 2 |
| 3 | 109.2239 | d3 | air |  |
| 4 | 50.1616 | 1.2 | 1.90366 / 31.31 | element 3 |
| 5 | 12.0806 | 6.8 | air |  |
| 6 | -100.4932 | 1.2 | 1.8042 / 46.51 | element 4 |
| 7 | 32.0847 | 0.5 | air |  |
| 8 | 22.5028 | 4 | 1.92286 / 20.88 | element 5 |
| 9 | 10044.2545 | d9 | air |  |
| 10 | -38.446 | 1 | 1.8061 / 33.27 | element 6 |
| 11 | -83.2624 | d11 | air |  |
| 12 | -116.2034 | 1 | 1.8042 / 46.51 | element 7 |
| 13 | -45.1463 | 1.2 | air |  |
| 14 | 14.8637 | 4 | 1.744 / 44.81 | element 8 |
| 15 | -18.7249 | 1 | 1.84666 / 23.78 | element 9 |
| 16 | 228.654 | 0.65 | air |  |
| 17 | infinity | 8.5459 | air | stop |
| 18 | 248.5826 | 6.8772 | 1.51443 / 63.3 | element 10, asphere |
| 19 | -7.7669 | 1 | 1.8042 / 46.51 | element 11 |
| 20 | -1159.7397 | 0.1 | air |  |
| 21 | 33.1411 | 3 | 1.58144 / 40.98 | element 12 |
| 22 | 3486.3112 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 18 | 84.1749 | -7.49845E-05 | -1.69086E-08 | -1.81387E-09 | 7.35712E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.40007 | mm | 0.0736 | printed | lens table of Table 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.76613 | mm | 0.0591 | printed | lens table of Table 1 in text.md |
| ih_1 | image height of the chief ray, magnitude | 40.37 deg, position 1 | 14.25 | mm | 0.285 | printed | lens table of Table 1 in text.md |
| f_2 | focal length | position 2 | 31.99983 | mm | 0.128 | printed | lens table of Table 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 24.1094 | mm | 0.0964 | printed | lens table of Table 1 in text.md |
| f_3 | focal length | position 3 | 52.00012 | mm | 0.208 | printed | lens table of Table 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 26.72106 | mm | 0.107 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
