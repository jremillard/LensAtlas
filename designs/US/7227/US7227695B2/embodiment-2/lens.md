# Zoom lens, 6 elements, 4.40 to 13.00 mm, f/3.5 to 6.3

- lens: US7227695B2/embodiment-2
- source: US7227695B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.40 to 13.00
- f_number: 3.5 to 6.3
- half_field_deg: 35.3 to 12.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 6 elements and 7
aspheric surfaces. The focal length is 4.40 to 13.00 mm at f/3.5 to 6.3, with a half field of 35.3
to 12.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d13 |
|---|---|---|---|---|---|---|
| 1 | 4.40 | 3.5 | 35.3 | 7.95 | 2.99 | 1.266649 |
| 2 | 7.60 | 4.6 | 20.9 | 3.18 | 5.31 | 1.267138 |
| 3 | 13.00 | 6.3 | 12.6 | 0.46 | 9.22 | 1.265715 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.838 | 0.5 | 1.883 / 40.8 | element 1 |
| 2 | 3.633 | 1.01 | air | asphere |
| 3 | 5.937 | 0.96 | 1.84666 / 23.8 | element 2, asphere |
| 4 | 11.973 | d4 | air | asphere |
| 5 | infinity | 0.2 | air | stop |
| 6 | 3.548 | 1.16 | 1.83481 / 42.7 | element 3, asphere |
| 7 | 125 | 1 | 1.6874 / 29.6 | element 4 |
| 8 | 1.999 | 1.8 | 1.59884 / 54.6 | element 5 |
| 9 | 7.987 | d9 | air | asphere |
| 10 | -5.409 | 0.9 | 1.63854 / 55.4 | element 6, asphere |
| 11 | -4.1 | 1 | air | asphere |
| 12 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 13 | infinity | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -6.3085e-05 | -8.5225e-06 |  |
| 3 | 0 | -0.00077823 | 6.2326e-05 | -1.2357e-05 |
| 4 | 0 | -0.0016913 | 2.1552e-05 | -1.6513e-05 |
| 6 | 0 | -0.00038972 | -8.9671e-05 |  |
| 9 | 0 | 0.010781 | 0.0016503 | 2e-05 |
| 10 | 0 | -0.0075191 | 0.00066822 | 4.4593e-06 |
| 11 | 0 | -0.0042498 | 0.00024916 | 2.5e-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.40 | mm | 0.0176 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 7.60 | mm | 0.0304 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 13.00 | mm | 0.052 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 2.6 | mm | 0.0104 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 2.6 | mm | 0.0104 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 2.6 | mm | 0.0104 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent gives the stop only in words, 0.2 in front of its surface 5. It is surface 5 here, so
  the later surfaces have a number that is higher by one than in the patent.
