# Zoom lens, 8 elements, 28.1 to 96.7 mm, f/4.6 to 10.2

- lens: US6025960A/lens-table-1
- source: US6025960A
- example: Lens table 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.1 to 96.7
- f_number: 4.6 to 10.2
- half_field_deg: 31.4 to 10
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom optical system". It has 8 elements
and 2 aspheric surfaces. The focal length is 28.1 to 96.7 mm at f/4.6 to 10.2, with a half field of
31.4 to 10 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d12 | d16 |
|---|---|---|---|---|---|---|
| 1 | 28.1 | 4.6 | 31.4 | 2.5368 | 11.8155 | 6.052502 |
| 2 | 51.9 | 6.9 | 17.9 | 9.181 | 5.3303 | 23.543336 |
| 3 | 96.7 | 10.2 | 10 | 13.5008 | 1.001 | 55.494082 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -45.9439 | 1.5051 | 1.84666 / 23.78 | element 1 |
| 2 | -158.3527 | 0.2059 | air |  |
| 3 | 18.8068 | 2.5887 | 1.51823 / 58.9 | element 2 |
| 4 | -106.4175 | d4 | air |  |
| 5 | -14.6617 | 1.2516 | 1.7 / 48.08 | element 3 |
| 6 | 18.6143 | 0.2316 | air |  |
| 7 | 18.6488 | 1.4565 | 1.78472 / 25.68 | element 4 |
| 8 | -148.8422 | 0.7319 | air |  |
| 9 | infinity | 0.9084 | air | stop |
| 10 | 18.9592 | 2.6589 | 1.78472 / 25.68 | element 5 |
| 11 | 9.6268 | 4.0922 | 1.63246 / 63.8 | element 6 |
| 12 | -15.4897 | d12 | air | asphere |
| 13 | -15.7416 | 2.6406 | 1.71736 / 29.51 | element 7, asphere |
| 14 | -13.0658 | 1.0895 | air |  |
| 15 | -11.369 | 1.2559 | 1.63246 / 63.8 | element 8 |
| 16 | 96.8487 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | -0.0226 | 1.037E-04 | 6.2929E-07 | -1.4207E-08 | 1.9763E-11 |
| 13 | 1.3723 | 1.1318E-04 | 4.3172E-07 | -1.899E-10 | 5.9852E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.1 | mm | 0.112 | printed | lens table of Lens table 1 in text.md |
| f_2 | focal length | position 2 | 51.9 | mm | 0.208 | printed | lens table of Lens table 1 in text.md |
| f_3 | focal length | position 3 | 96.7 | mm | 0.387 | printed | lens table of Lens table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
