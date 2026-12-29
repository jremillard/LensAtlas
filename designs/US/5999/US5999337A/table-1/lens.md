# Camera lens, 6 elements, 5.4 mm, f/2.8

- lens: US5999337A/table-1
- source: US5999337A
- example: Table 1, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.4
- f_number: 2.8
- half_field_deg: 33.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Lens system for electronic
photography". It has 6 elements and 2 aspheric surfaces. The focal length is 5.4 mm at f/2.8, with a
half field of 33.4 degrees.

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
- Half field: 33.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.119 | 1.2 | 1.6691 / 55.4 | element 1, asphere |
| 2 | 2.944 | 2.12 | air |  |
| 3 | 14.9 | 1.8 | 1.84666 / 23.8 | element 2 |
| 4 | -158 | 1.54 | air |  |
| 5 | infinity | 2.87 | air | stop in the patent, stop |
| 6 | -11.166 | 2.3 | 1.58913 / 61.2 | 5 in the patent, element 3 |
| 7 | -5.31 | 0.1 | air | 6 in the patent |
| 8 | 16.042 | 2.65 | 1.7725 / 49.6 | 7 in the patent, element 4 |
| 9 | -8.263 | 1.2 | 1.84666 / 23.8 | 8 in the patent, element 5 |
| 10 | 21.273 | 0.51 | air | 9 in the patent |
| 11 | 9.969 | 2.15 | 1.755 / 45.5 | 10 in the patent, element 6, asphere |
| 12 | -128.547 | 3.54 | air | 11 in the patent |
| 13 | infinity | 5 | 1.51633 / 64.1 | 12 in the patent |
| 14 | infinity | 0.004345 | air | 13 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 1.3536E-03 | -2.0128E-05 | 1.9772E-06 |
| 11 | -1 | -3.9891E-04 | 9.724E-06 | -4.4165E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.4 | mm | 0.051 | printed | lens table of Table 1 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 6.84 | mm | 0.0274 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
