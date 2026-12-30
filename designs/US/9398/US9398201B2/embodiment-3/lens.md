# Zoom lens, 18 elements, 14.56 to 239.998 mm, f/3.64 to 6.55

- lens: US9398201B2/embodiment-3
- source: US9398201B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.56 to 239.998
- f_number: 3.64 to 6.55
- half_field_deg: 39.77 to 2.57
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Zoom lens
system, interchangeable lens apparatus and camera system". It has 18 elements and 3 aspheric
surfaces. The focal length is 14.56 to 239.998 mm at f/3.64 to 6.55, with a half field of 39.77 to
2.57 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 14 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d28 | d30 | d32 | d34 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 14.56 | 3.64005 | 39.767 | 0.45 | 31.3272 | 1.5536 | 6.4616 | 0.45 | 18.819272 |
| 2 | 59.1134 | 5.72043 | 10.0946 | 30.3728 | 7.5758 | 6.2259 | 6.9293 | 15.6534 | 18.818897 |
| 3 | 239.9977 | 6.55272 | 2.5655 | 64.1617 | 1 | 1.6 | 13.9918 | 29.4894 | 18.813477 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 95.8726 | 1.8 | 1.68893 / 31.2 | element 1 |
| 2 | 56.4638 | 6.1115 | 1.497 / 81.6 | element 2 |
| 3 | -499.0737 | 0.2 | air |  |
| 4 | 62.8733 | 3.6162 | 1.497 / 81.6 | element 3 |
| 5 | 190.296 | d5 | air |  |
| 6 | 48.9469 | 1 | 1.883 / 40.8 | element 4 |
| 7 | 13.9483 | 6.2519 | air |  |
| 8 | -46.9348 | 0.7 | 1.83481 / 42.7 | element 5 |
| 9 | 62.7227 | 0.2 | air |  |
| 10 | 28.8312 | 2.9059 | 1.94595 / 18 | element 6 |
| 11 | -193.3659 | 2.0288 | air |  |
| 12 | -21.4908 | 0.7 | 1.8042 / 46.5 | element 7 |
| 13 | -62.2323 | d13 | air |  |
| 14 | infinity | 1.5 | air | stop |
| 15 | 15.7469 | 1.404 | 1.92286 / 20.9 | element 8 |
| 16 | 22.249 | 0.6769 | air |  |
| 17 | 45.7086 | 0.8 | 1.80998 / 40.9 | element 9 |
| 18 | 31.1586 | 0.2 | air | asphere |
| 19 | 16.9702 | 3.429 | 1.48749 / 70.4 | element 10 |
| 20 | -44.4315 | 0.2 | air |  |
| 21 | 39.7576 | 0.6 | 1.80518 / 25.5 | element 11 |
| 22 | 10.9373 | 2.0536 | 1.48749 / 70.4 | element 12 |
| 23 | 18.672 | 1.5344 | air |  |
| 24 | 24.1437 | 4.6066 | 1.525 / 70.3 | element 13, asphere |
| 25 | -15.4121 | 0.6 | 1.56732 / 42.8 | element 14 |
| 26 | -37.6011 | 1.478 | air |  |
| 27 | 102.8728 | 1.82 | 1.51823 / 59 | element 15 |
| 28 | -30.1785 | d28 | air |  |
| 29 | 72.4647 | 0.7 | 1.525 / 70.3 | element 16 |
| 30 | 12.8392 | d30 | air | asphere |
| 31 | -14.9697 | 0.7 | 1.59282 / 68.6 | element 17 |
| 32 | -26.8493 | d32 | air |  |
| 33 | -99.7809 | 3.122 | 1.71736 / 29.5 | element 18 |
| 34 | -31.86 | d34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 18 | 0 | 4.95875E-05 | 9.01806E-08 | -2.48303E-10 | 4.55887E-12 |
| 24 | 0 | -2.41997E-05 | 0 | 0 | 0 |
| 30 | 0 | -2.17117E-05 | -9.9619E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.56 | mm | 0.0582 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 18.819 | mm | 0.0753 | printed | lens table of Embodiment 3 in text.md |
| ih_1 | image height of the chief ray, magnitude | 39.767 deg, position 1 | 10.815 | mm | 0.216 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 59.1134 | mm | 0.236 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 18.819 | mm | 0.0753 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 239.9977 | mm | 0.96 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 18.819 | mm | 0.12 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
