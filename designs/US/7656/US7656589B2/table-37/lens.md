# Zoom lens, 12 elements, 4.78 to 45.95 mm

- lens: US7656589B2/table-37
- source: US7656589B2
- example: Table 37, TABLE-US-00037 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.78 to 45.95
- f_number: not given
- half_field_deg: 8.73 to 4.39
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 12 elements and 5 aspheric surfaces. The focal length is 4.78 to 45.95 mm, with a half field
of 8.73 to 4.39 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 10.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d16 | d19 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.78 | not given | not given | 0.7 | 14.748 | 3.709 | 3.375 | 0.882793 |
| 2 | 22.99 | not given | 8.73 | 15.584 | 2.626 | 8.516 | 9.593 | 0.897064 |
| 3 | 45.95 | not given | 4.39 | 22.899 | 0.8 | 12.142 | 5.52 | 0.910291 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.112 | 0.9 | 1.84666 / 23.8 | element 1 |
| 2 | 29.475 | 3.614 | 1.497 / 81.6 | element 2 |
| 3 | -133.344 | 0.15 | air |  |
| 4 | 23.102 | 2.43 | 1.72916 / 54.7 | element 3 |
| 5 | 47.607 | d5 | air |  |
| 6 | 87.187 | 1 | 1.8047 / 41 | element 4 |
| 7 | 4.589 | 3.274 | air | asphere |
| 8 | -12.275 | 0.7 | 1.48749 / 70.4 | element 5 |
| 9 | 24.918 | 1.676 | 1.9982 / 20.6 | element 6 |
| 10 | -43.867 | d10 | air | stop, asphere |
| 11 | infinity | 0.7 | air |  |
| 12 | 5.348 | 2.132 | 1.497 / 81.6 | element 7 |
| 13 | 2000 | 1.717 | air |  |
| 14 | 13.426 | 1.2 | 1.80359 / 40.8 | element 8, asphere |
| 15 | -2000 | 0.6 | 1.84666 / 23.8 | element 9 |
| 16 | 8.914 | d16 | air |  |
| 17 | 15.17 | 2.4 | 1.48749 / 70.4 | element 10 |
| 18 | -17.216 | 0.67 | 1.84666 / 23.8 | element 11 |
| 19 | -28.127 | d19 | air |  |
| 20 | 50.051 | 1.5 | 1.5168 / 64.2 | element 12, asphere |
| 21 | -56.014 | 1.324 | air | asphere |
| 22 | infinity | 0.9 | 1.5168 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -1 | -3.17E-04 | 4.29E-07 | -7.98E-09 | -3.44E-08 |
| 10 | -1 | -1.83E-04 | -4.49E-06 | 1.14E-07 | -1.15E-08 |
| 14 | -1 | -1.13E-03 | 1.66E-06 | -1E-05 | 6.05E-07 |
| 20 | -1 | -1.01E-04 | -2.97E-05 | -1.49E-06 | 7.65E-08 |
| 21 | -1 | 7.77E-04 | -1.31E-04 | 3.06E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.78 | mm | 0.0191 | printed | TABLE-US-00037 or the text next to it |
| f_2 | focal length | position 2 | 22.99 | mm | 0.092 | printed | TABLE-US-00037 or the text next to it |
| f_3 | focal length | position 3 | 45.95 | mm | 0.184 | printed | TABLE-US-00037 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
