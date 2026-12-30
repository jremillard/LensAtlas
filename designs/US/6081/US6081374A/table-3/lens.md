# Camera lens, 7 elements, 4.22 mm, f/2.5

- lens: US6081374A/table-3
- source: US6081374A
- example: Table 3, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.22
- f_number: 2.5
- half_field_deg: 29.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Branch image pickup and view
system". It has 7 elements and 2 aspheric surfaces. The focal length is 4.22 mm at f/2.5, with a
half field of 29.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.606 | 1.46 | 1.84666 / 23.8 | element 1 |
| 2 | infinity | 0.57 | air |  |
| 3 | -40 | 1.3 | 1.6691 / 55.4 | element 2 |
| 4 | 5 | 13.24 | air | asphere |
| 5 | 6.123 | 1.5 | 1.804 / 46.6 | element 3 |
| 6 | -55.21 | 0.59 | air |  |
| 7 | -9.763 | 0.8 | 1.68893 / 31.1 | element 4 |
| 8 | 5 | 1.54 | air |  |
| 9 | 11.19 | 1.8 | 1.72916 / 54.7 | element 5 |
| 10 | -8.146 | 0.8 | air |  |
| 11 | infinity | 5.6 | 1.51633 / 64.1 |  |
| 12 | infinity | 0.79 | air |  |
| 13 | 11.05 | 2 | 1.7725 / 49.6 | element 6 |
| 14 | -11.05 | 0.18 | air |  |
| 15 | -7.9 | 0.8 | 1.84666 / 23.8 | element 7 |
| 16 | -128.179 | 0.4 | air |  |
| 17 | infinity | 1.2 | 1.51633 / 64.1 |  |
| 18 | infinity | 1.37 | 1.49782 / 66.8 |  |
| 19 | infinity | 0.1 | air |  |
| 20 | infinity | 0.75 | 1.51633 / 64.1 |  |
| 21 | infinity | 1.192417 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | -9E-04 | 1.34E-06 | 1.99E-06 |
| 21 | 0 | -5.2E-05 | -1.13E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.22 | mm | 0.0169 | printed | lens table of Table 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 1.19 | mm | 0.006 | printed | lens table of Table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
