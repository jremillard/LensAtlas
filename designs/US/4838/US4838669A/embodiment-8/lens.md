# Zoom lens, 7 elements, 35 to 70 mm, f/4.5 to 5.6

- lens: US4838669A/embodiment-8
- source: US4838669A
- example: Embodiment 8, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35 to 70
- f_number: 4.5 to 5.6
- half_field_deg: 31.7 to 17.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact zoom lens system". It has 7
elements and 2 aspheric surfaces. The focal length is 35 to 70 mm at f/4.5 to 5.6, with a half field
of 31.7 to 17.15 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d15 |
|---|---|---|---|---|---|
| 1 | 35 | 4.5 | 31.7 | 10.776 | 6.99884 |
| 2 | 50 | not given | not given | 4.563 | 22.70211 |
| 3 | 70 | 5.6 | 17.15 | 0.421 | 43.639472 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.716 | 2.46 | 1.69895 / 30.12 | element 1 |
| 2 | 29.382 | 2.2 | air |  |
| 3 | -17.806 | 1.2 | 1.80518 / 25.43 | element 2 |
| 4 | 403.814 | 1.66 | air |  |
| 5 | -159.395 | 3.31 | 1.56732 / 42.83 | element 3 |
| 6 | -30.488 | 0.15 | air |  |
| 7 | 28.774 | 3.34 | 1.57099 / 50.8 | element 4 |
| 8 | -19.864 | 1.5 | air | asphere |
| 9 | infinity | d9 | air | stop |
| 10 | -82.537 | 3.9 | 1.53172 / 48.9 | element 5 |
| 11 | -20.168 | 0.15 | air |  |
| 12 | -58.177 | 1.2 | 1.744 / 44.73 | element 6 |
| 13 | 93.261 | 5.77 | air |  |
| 14 | -11.777 | 1.75 | 1.72916 / 54.68 | element 7, asphere |
| 15 | -29.056 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -2.8307 | -1.0512E-06 | 8.7547E-08 | 7.6884E-10 | -1.2464E-11 |
| 14 | 0.0075 | 1.1148E-05 | 5.7883E-08 | -1.3852E-09 | 1.6894E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35 | mm | 0.14 | printed | lens table of Embodiment 8 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 8 in text.md |
| f_3 | focal length | position 3 | 70 | mm | 0.28 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
