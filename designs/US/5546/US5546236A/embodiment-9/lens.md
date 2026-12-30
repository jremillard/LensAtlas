# Camera lens, 5 elements, 100 mm, f/2.9

- lens: US5546236A/embodiment-9
- source: US5546236A
- example: Embodiment 9, in text.md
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
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.338 | 8.92 | 1.7725 / 49.66 | element 1 |
| 2 | 44.843 | 1.75 | air |  |
| 3 | 68.119 | 2.96 | 1.69895 / 30.12 | element 2 |
| 4 | 24.191 | 5.92 | air | asphere |
| 5 | 40.789 | 6.29 | 1.83481 / 42.72 | element 3 |
| 6 | -785.446 | 2.96 | 1.60342 / 38.01 | element 4 |
| 7 | 47.999 | 2.96 | air |  |
| 8 | infinity | 3.1 | air | stop |
| 9 | -712.561 | 15.36 | 1.618 / 63.38 | element 5 |
| 10 | -96.965 | 62.213081 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.032 | 3.0247E-06 | 3.1266E-09 | 3.2717E-11 | -2.6578E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 9 in text.md |
| bf | paraxial focus from the last surface of the table |  | 62.22 | mm | 0.249 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
