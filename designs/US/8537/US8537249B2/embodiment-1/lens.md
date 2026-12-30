# Zoom lens, 15 elements, 17.5102 to 82.4514 mm, f/3.6056 to 5.76841

- lens: US8537249B2/embodiment-1
- source: US8537249B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 17.5102 to 82.4514
- f_number: 3.6056 to 5.76841
- half_field_deg: 34.9581 to 7.1446
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 15 elements and 5 aspheric surfaces. The focal length is
17.5102 to 82.4514 mm at f/3.6056 to 5.76841, with a half field of 34.96 to 7.145 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d15 | d19 | d24 | d26 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 17.5102 | 3.6056 | 34.9581 | 1 | 27.4284 | 1.6558 | 3.1 | 16.0542 | 14.950131 |
| 2 | 37.9943 | 4.94468 | 15.4609 | 15.3826 | 11.9913 | 2.7102 | 7.2621 | 11.8921 | 14.950183 |
| 3 | 82.4514 | 5.76841 | 7.1446 | 27.5197 | 1 | 1.5644 | 11.7759 | 7.3786 | 14.94961 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.2046 | 1.2 | 1.84666 / 23.8 | element 1 |
| 2 | 29.6988 | 8.1043 | 1.72916 / 54.7 | element 2 |
| 3 | -489.5563 | 0.1436 | 1.5134 / 52.9 | element 3 |
| 4 | -312.868 | d4 | air | asphere |
| 5 | -277.3553 | 0.95 | 1.91082 / 35.2 | element 4 |
| 6 | 12.9773 | 3.8376 | air |  |
| 7 | -35.4421 | 1.2 | 1.694 / 56.3 | element 5, asphere |
| 8 | 31.6782 | 0.15 | air |  |
| 9 | 22.2216 | 2.3852 | 1.94595 / 18 | element 6 |
| 10 | 182.3018 | d10 | air |  |
| 11 | 13.5583 | 3.0013 | 1.68893 / 31.2 | element 7 |
| 12 | 66.9335 | 0.15 | air |  |
| 13 | 23.9304 | 0.6 | 1.90366 / 31.3 | element 8 |
| 14 | 9.5518 | 3.4507 | 1.5067 / 70.5 | element 9 |
| 15 | 315.4854 | d15 | air | asphere |
| 16 | infinity | 3.5 | air | stop |
| 17 | 31.8249 | 3.2047 | 1.587 / 59.6 | element 10, asphere |
| 18 | -10.701 | 0.5 | 1.84666 / 23.8 | element 11 |
| 19 | -19.1989 | d19 | air |  |
| 20 | 60.6783 | 0.6 | 1.91082 / 35.2 | element 12 |
| 21 | 13.211 | 2.191 | air |  |
| 22 | -10.4201 | 0.5 | 1.7725 / 49.6 | element 13 |
| 23 | 775.0351 | 3.1907 | 1.7495 / 35 | element 14 |
| 24 | -12.0131 | d24 | air |  |
| 25 | 22.9093 | 4.9523 | 1.5067 / 70.5 | element 15 |
| 26 | -448.7365 | d26 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 1.68276E-06 | -7.01770E-10 | 0 | 0 |
| 7 | 0 | 6.70850E-06 | -1.69169E-07 | 2.77845E-09 | -2.11675E-11 |
| 15 | 0 | 8.00986E-05 | 2.24469E-07 | -7.00519E-10 | 3.20233E-11 |
| 17 | 0 | -8.47688E-06 | 2.02650E-07 | -1.08409E-08 | 2.03356E-10 |
| 26 | 0 | 7.93948E-06 | -5.27311E-08 | 1.48156E-11 | 4.16705E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.5102 | mm | 0.07 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 37.9943 | mm | 0.152 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 82.4514 | mm | 0.33 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.95 | mm | 0.0598 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 14.95 | mm | 0.0598 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 14.95 | mm | 0.0598 | printed | lens table of Embodiment 1 in text.md |
| ih_1 | image height of the chief ray, magnitude | 34.9581 deg, position 1 | 10.815 | mm | 0.216 | printed | lens table of Embodiment 1 in text.md |
| ih_2 | image height of the chief ray, magnitude | 15.4609 deg, position 2 | 10.815 | mm | 0.216 | printed | lens table of Embodiment 1 in text.md |
| ih_3 | image height of the chief ray, magnitude | 7.1446 deg, position 3 | 10.815 | mm | 0.216 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
