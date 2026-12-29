# Camera lens, 6 elements, 6.2 mm, f/3.5

- lens: US5999324A/embodiment-3
- source: US5999324A
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.2
- f_number: 3.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Co., Ltd. from the patent "Optical system for focusing an object up on an
image surface of a solid-state image device". It has 6 elements and one aspheric surface. The focal
length is 6.2 mm at f/3.5.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.168 | 0.434 | 1.58313 / 59.38 | element 1 |
| 2 | 221.093 | 4.156 | air | asphere |
| 3 | 6.633 | 1.427 | 1.7859 / 44.19 | element 2 |
| 4 | -28.421 | 1.613 | air |  |
| 5 | infinity | 1.117 | air | stop |
| 6 | -4.272 | 0.434 | 1.84666 / 23.89 | element 3 |
| 7 | 12.396 | 0.124 | air |  |
| 8 | -81.56 | 1 | 1.79952 / 42.24 | element 4 |
| 9 | -4.425 | 0 | air |  |
| 10 | 121.374 | 1 | 1.7859 / 44.19 | element 5 |
| 11 | -8.077 | 2 | air |  |
| 12 | infinity | 4.3 | 1.5168 / 64.2 |  |
| 13 | infinity | 2 | air |  |
| 14 | infinity | 1.1 | 1.5168 / 64.2 | element 6 |
| 15 | -10.767 | 0.99316 | air | to the image |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 2 | 0 | 1.5479E-01 | 2.5578E-03 | 6.5957E-05 | 3.0586E-06 | 1.5978E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.2 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
