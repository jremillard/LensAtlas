# Zoom lens, 7 elements, 5.1 to 19.7 mm, f/2.6 to 5.9

- lens: US7957071B2/embodiment-4
- source: US7957071B2
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 5.1 to 19.7
- f_number: 2.6 to 5.9
- half_field_deg: 40.5 to 11.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Focus adjustment method of zoom lens system". It
has 7 elements and 6 aspheric surfaces. The focal length is 5.1 to 19.7 mm at f/2.6 to 5.9, with a
half field of 40.5 to 11.8 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: behind surface 6, at the distance s6 in the table, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | s6 | d6 | d11 | d13 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.1 | 2.6 | 40.5 | 17.17 | 17.77 | 3.73 | 2.52 | 0.60332 |
| 2 | 6.6 | 2.9 | 33.3 | 11.82 | 12.42 | 4.78 | 2.9 | 0.595809 |
| 3 | 9.2 | 3.5 | 24.4 | 7.77 | 8.37 | 8.09 | 2.4 | 0.60464 |
| 4 | 12.9 | 4.4 | 17.7 | 4.63 | 5.23 | 12.33 | 1.87 | 0.617574 |
| 5 | 19.7 | 5.9 | 11.8 | 1.76 | 2.36 | 19.15 | 1.4 | 0.634016 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.762 | 0.7 | 1.7725 / 49.6 | element 1 |
| 2 | 6.964 | 3 | air |  |
| 3 | 58.372 | 0.8 | 1.54358 / 55.7 | element 2, asphere |
| 4 | 27.33 | 0.1 | air | asphere |
| 5 | 15.729 | 1.4 | 1.94595 / 18 | element 3 |
| 6 | 27.891 | d6 | air |  |
| 7 | 6.173 | 1.98 | 1.58989 / 66.8 | element 4, asphere |
| 8 | -19.384 | 0.1 | air | asphere |
| 9 | 7.016 | 1.72 | 1.7725 / 49.6 | element 5 |
| 10 | -12.396 | 1 | 1.8061 / 33.3 | element 6 |
| 11 | 3.537 | d11 | air |  |
| 12 | 32.79 | 2 | 1.54358 / 55.7 | element 7, asphere |
| 13 | -13.104 | d13 | air | asphere |
| 14 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 15 | infinity | 0.51 | air |  |
| 16 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1 | -1.2253E-03 | 4.937E-05 | -6.5575E-07 |  |
| 4 | -1 | -1.3716E-03 | 5.1331E-05 | -7.9703E-07 | -2.3075e-10 |
| 7 | -1 | 1.3698E-06 | 9.698E-06 | -8.3521E-07 |  |
| 8 | -1 | 1.4378E-04 | 1.3208E-05 | -1.4593E-06 |  |
| 12 | -1 | -1.581E-04 | 3.8927E-05 | -1.1704E-06 | 8.4406e-09 |
| 13 | -1 | 3.2188E-05 | 1.1336E-05 | 6.7536E-07 | -3.3338e-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.1 | mm | 0.05 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 6.6 | mm | 0.05 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 9.2 | mm | 0.05 | printed | lens table of Embodiment 4 in text.md |
| f_4 | focal length | position 4 | 12.9 | mm | 0.0516 | printed | lens table of Embodiment 4 in text.md |
| f_5 | focal length | position 5 | 19.7 | mm | 0.0788 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts it 0.6 mm in front of surface 7. s6 in the table is d6 less 0.6 mm.
