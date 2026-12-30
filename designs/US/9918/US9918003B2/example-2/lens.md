# Miniature camera lens, 6 elements, 5.2 mm, f/2.88

- lens: US9918003B2/example-2
- source: US9918003B2
- example: Example 2, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.2
- f_number: 2.88
- half_field_deg: 36.69
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by CANON KABUSHIKI KAISHA from the patent "Control apparatus, image pickup
apparatus, image pickup system, lens apparatus, control method, and non-transitory computer-readable
storage medium". It has 6 elements and 12 aspheric surfaces. The focal length is 5.2 mm at f/2.88,
with a half field of 36.69 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.69 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -42.834 | 1.3 | 1.72916 / 54.7 | element 1, asphere |
| 2 | 3.863 | 1.95 | air | asphere |
| 3 | 10.061 | 1.4 | 1.5924 / 68.3 | element 2, asphere |
| 4 | -254.805 | 0.97 | air | asphere |
| 5 | infinity | 0.2 | air | stop |
| 6 | 60.619 | 0.8 | 1.80518 / 25.4 | element 3, asphere |
| 7 | 15.022 | 0.2 | air | asphere |
| 8 | 12.585 | 1.2 | 1.64 / 60.1 | element 4, asphere |
| 9 | -6.869 | 1.35 | air | asphere |
| 10 | 6.405 | 1.8 | 1.5924 / 68.3 | element 5, asphere |
| 11 | -9.227 | 1.28 | air | asphere |
| 12 | 42.308 | 1 | 1.84666 / 23.8 | element 6, asphere |
| 13 | 4.861 | 4.541547 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | -90 | 1.68209E-03 | 2.18378E-05 |
| 2 | 1.56201 | 2.31919E-04 | 2.49857E-05 |
| 3 | 15.6344 | -2.30989E-03 | -3.90307E-04 |
| 4 | -90 | 8.76797E-04 | -3.09096E-04 |
| 6 | -90 | 7.22417E-04 | 1.69814E-04 |
| 7 | -52.8938 | 3.20245E-03 | 2.6331E-04 |
| 8 | -33.1531 | 3.3248E-03 | -1.76152E-05 |
| 9 | -1.14135 | -8.15775E-04 | 3.19305E-06 |
| 10 | -8.67401 | 2.26418E-03 | -3.63267E-04 |
| 11 | 2.68548 | -2.16758E-03 | -4.66522E-05 |
| 12 | 90 | -8.67976E-03 | 6.91067E-04 |
| 13 | -5.35623 | 9.73749E-04 | 7.24657E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.2 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 4.55 | mm | 0.0182 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
