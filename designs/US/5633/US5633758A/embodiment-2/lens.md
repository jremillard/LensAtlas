# Camera lens, 4 elements, 184.5 mm, f/9

- lens: US5633758A/embodiment-2
- source: US5633758A
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 184.5
- f_number: 9
- half_field_deg: 15.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Co., Ltd. from the patent "Variable magnification lens system". It has 4
elements and 3 aspheric surfaces. The focal length is 184.5 mm at f/9, with a half field of 15.1
degrees.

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
- Half field: 15.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -39.78 | 5.1 | 1.8467 / 23.8 | element 1, asphere |
| 2 | -68.84 | 8.1 | air | asphere |
| 3 | 123.49 | 10.3 | 1.671 / 51.7 | element 2 |
| 4 | -53.99 | 4.9 | air |  |
| 5 | infinity | 12.505 | air | stop |
| 6 | -169.51 | 7.2 | 1.744 / 44.9 | element 3, asphere |
| 7 | -43.39 | 4.6 | air |  |
| 8 | -39.84 | 3.5 | 1.7856 / 42.8 | element 4 |
| 9 | 263.81 | 142.743914 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.2489E-06 | 1.5782E-08 | -3.0967E-11 | -3.2367E-15 |
| 2 | 0 | 3.6399E-06 | 9.1574E-09 | 6.1421E-12 | -5.6769E-14 |
| 6 | 0 | -4.7504E-07 | -1.2528E-09 | 1.1014E-11 | -5.4139E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 184.5 | mm | 0.738 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
