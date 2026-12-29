# Zoom lens, 7 elements, 39 to 112 mm, f/3.8 to 10.9

- lens: US6456442B1/embodiment-1-lens-table-3
- source: US6456442B1
- example: Embodiment 1 lens table 3, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 112
- f_number: 3.8 to 10.9
- half_field_deg: 28.3 to 10.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi, Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system and a focusing
method thereof". It has 7 elements and one aspheric surface. The focal length is 39 to 112 mm at
f/3.8 to 10.9, with a half field of 28.3 to 10.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d10 | d14 |
|---|---|---|---|---|---|---|
| 1 | 39 | 3.8 | 28.3 | 3 | 12.58 | 9.455662 |
| 2 | 60 | 6 | 19.5 | 2 | 6.64 | 27.808861 |
| 3 | 112 | 10.9 | 10.9 | 1.5 | 1.57 | 73.026005 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.17 | 2.27 | 1.48 / 68.2 | element 1 |
| 2 | 24.388 | 2 | air |  |
| 3 | -13.658 | 1.8 | 1.834 / 37.2 | element 2 |
| 4 | -30.808 | 0.6 | air |  |
| 5 | -42.028 | 2.4 | 1.4875 / 70.4 | element 3 |
| 6 | -14.12 | d6 | air |  |
| 7 | 43.414 | 3.16 | 1.51823 / 59 | element 4 |
| 8 | -9.824 | 1.4 | 1.804 / 46.6 | element 5 |
| 9 | -16.762 | 1 | air |  |
| 10 | infinity | d10 | air | stop in the patent, stop |
| 11 | -40.09 | 2.53 | 1.58547 / 29.9 | 10 in the patent, element 6, asphere |
| 12 | -23.91 | 4.94 | air | 11 in the patent |
| 13 | -11.593 | 1.5 | 1.713 / 53.9 | 12 in the patent, element 7 |
| 14 | -98.679 | d14 | air | 13 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | 2.853E-05 | 4.169E-07 | 4.076E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | lens table of Embodiment 1 lens table 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.45 | mm | 0.0378 | printed | lens table of Embodiment 1 lens table 3 in text.md |
| f_2 | focal length | position 2 | 60 | mm | 0.24 | printed | lens table of Embodiment 1 lens table 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 27.77 | mm | 0.111 | printed | lens table of Embodiment 1 lens table 3 in text.md |
| f_3 | focal length | position 3 | 112 | mm | 0.448 | printed | lens table of Embodiment 1 lens table 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 72.99 | mm | 0.292 | printed | lens table of Embodiment 1 lens table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
