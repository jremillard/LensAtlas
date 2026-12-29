# Zoom lens, 13 elements, 36.033 to 103 mm, f/3.6 to 4.3

- lens: US5000551A/embodiment-7
- source: US5000551A
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.033 to 103
- f_number: 3.6 to 4.3
- half_field_deg: 32.45 to 11.25
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 13 elements and one aspheric
surface. The focal length is 36.033 to 103 mm at f/3.6 to 4.3, with a half field of 32.45 to 11.25
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 13. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d17 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 36.0329 | 3.6 | 32.45 | 1.8185 | 14.4699 | 8.7976 | 41.48586 |
| 2 | 59.9997 | not given | not given | 14.9331 | 8.8867 | 7.5612 | 48.30543 |
| 3 | 102.9999 | 4.3 | 11.25 | 25.9585 | 2.4707 | 8.2439 | 54.03872 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 118.343 | 1.5 | 1.86074 / 23 | element 1 |
| 2 | 58.652 | 7.3 | 1.5186 / 69.9 | element 2 |
| 3 | -122.366 | 0.1 | air |  |
| 4 | 33.396 | 3.8 | 1.6968 / 55.6 | element 3 |
| 5 | 52.877 | d5 | air |  |
| 6 | 61.938 | 1.5 | 1.6968 / 55.6 | element 4, asphere |
| 7 | 13.009 | 5.1 | air |  |
| 8 | -24.778 | 2.4 | 1.80458 / 25.5 | element 5 |
| 9 | -16.249 | 1.2 | 1.7481 / 52.3 | element 6 |
| 10 | 172.526 | 0.2 | air |  |
| 11 | 29.98 | 2.3 | 1.80458 / 25.5 | element 7 |
| 12 | 80.762 | d12 | air |  |
| 13 | 42.555 | 3.5 | 1.5168 / 64.1 | element 8 |
| 14 | -38.088 | 0.1 | air |  |
| 15 | 21.789 | 6.2 | 1.50137 / 56.4 | element 9 |
| 16 | -21.658 | 3 | 1.80384 / 33.9 | element 10 |
| 17 | 56.88 | d17 | air |  |
| 18 | 293.077 | 4.5 | 1.6172 / 54 | element 11 |
| 19 | -22.932 | 0.1 | air |  |
| 20 | 80.751 | 3.3 | 1.6516 / 58.5 | element 12 |
| 21 | -61.128 | 2.4 | air |  |
| 22 | -19.591 | 1.2 | 1.79631 / 40.9 | element 13 |
| 23 | -274.524 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -4.308E-06 | -9.156E-08 | 7.541E-10 | -3.154E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.0329 | mm | 0.144 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 59.9997 | mm | 0.24 | printed | lens table of Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 102.9999 | mm | 0.412 | printed | lens table of Embodiment 7 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 41.4869 | mm | 0.166 | printed | lens table of Embodiment 7 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 48.3064 | mm | 0.193 | printed | lens table of Embodiment 7 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 54.0396 | mm | 0.216 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the patent only says that it lies between the second and the third lens group. It does not
  say at what distance, so surface 13 next to it is used.
