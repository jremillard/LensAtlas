# Camera lens, 5 elements, 100 mm, f/2.9

- lens: US5546236A/embodiment-10
- source: US5546236A
- example: Embodiment 10, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.9
- half_field_deg: 32.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Wide-angle photographic lens system". It
has 5 elements and one aspheric surface. The focal length is 100 mm at f/2.9, with a half field of
32.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.277 | 10.72 | 1.7725 / 49.66 | element 1 |
| 2 | 106.435 | 1.48 | air |  |
| 3 | 274.603 | 2.93 | 1.6727 / 32.1 | element 2 |
| 4 | 27.014 | 6.86 | air | asphere |
| 5 | 65.648 | 6.8 | 1.8044 / 39.58 | element 3 |
| 6 | 87.65 | 2.37 | air |  |
| 7 | infinity | 1.18 | air | stop |
| 8 | 302.319 | 9.13 | 1.7725 / 49.66 | element 4 |
| 9 | -33.7 | 2.96 | 1.54869 / 45.55 | element 5 |
| 10 | 1794.209 | 67.986558 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.0799 | 2.8017E-06 | 6.6547E-09 | -4.1277E-13 | 1.8896E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 10 in text.md |
| bf | paraxial focus from the last surface of the table |  | 68 | mm | 0.272 | printed | lens table of Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
