# Zoom lens, 12 elements, 18.401 to 52 mm, f/3.64 to 5.9

- lens: US10663704B2/table-2
- source: US10663704B2
- example: Table 2, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.401 to 52
- f_number: 3.64 to 5.9
- half_field_deg: 38.66 to 15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, imaging device and method for
manufacturing the zoom lens". It has 12 elements and one aspheric surface. The focal length is
18.401 to 52 mm at f/3.64 to 5.9, with a half field of 38.66 to 15 degrees. The table gives 3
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

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 18.40098 | 3.64 | 38.66 | 0.79731 | 4.43546 | 15.72774 | 14.785608 |
| 2 | 31.99898 | not given | not given | 5.94803 | 4.0617 | 6.29491 | 23.94102 |
| 3 | 52.00021 | 5.9 | 15 | 26.60122 | 5.95917 | 2.048 | 27.284784 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.9725 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | 32.4747 | 9 | 1.755 / 52.34 | element 2 |
| 3 | 116.1757 | d3 | air |  |
| 4 | 30.2911 | 1.2 | 1.90366 / 31.31 | element 3 |
| 5 | 12.6889 | 8 | air |  |
| 6 | 376.8193 | 1.2 | 1.8042 / 46.51 | element 4 |
| 7 | 17.0572 | 1 | air |  |
| 8 | 17.4828 | 4.5 | 1.92286 / 20.88 | element 5 |
| 9 | 97.6208 | d9 | air |  |
| 10 | -46.5874 | 1 | 1.8061 / 33.27 | element 6 |
| 11 | -216.599 | d11 | air |  |
| 12 | -207.7276 | 1 | 1.8042 / 46.51 | element 7 |
| 13 | -89.3144 | 1.2 | air |  |
| 14 | 13.2573 | 3.5 | 1.744 / 44.81 | element 8 |
| 15 | -14.407 | 0.8 | 1.84666 / 23.78 | element 9 |
| 16 | -245.5609 | 2 | air |  |
| 17 | infinity | 5.7557 | air | stop |
| 18 | -72.5541 | 8 | 1.5168 / 63.88 | element 10, asphere |
| 19 | -8.6684 | 1 | 1.816 / 46.59 | element 11 |
| 20 | 692.0816 | 0.1 | air |  |
| 21 | 36.4834 | 2.8 | 1.60342 / 38.03 | element 12 |
| 22 | -127.2725 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 18 | 84.1749 | -1.50694E-04 | -1.49843E-06 | -1.81387E-09 | -4.41763E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.40098 | mm | 0.0736 | printed | lens table of Table 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.78536 | mm | 0.0591 | printed | lens table of Table 2 in text.md |
| ih_1 | image height of the chief ray, magnitude | 38.66 deg, position 1 | 14.25 | mm | 0.285 | printed | lens table of Table 2 in text.md |
| f_2 | focal length | position 2 | 31.99898 | mm | 0.128 | printed | lens table of Table 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 23.94059 | mm | 0.0958 | printed | lens table of Table 2 in text.md |
| f_3 | focal length | position 3 | 52.00021 | mm | 0.208 | printed | lens table of Table 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 27.28426 | mm | 0.109 | printed | lens table of Table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
