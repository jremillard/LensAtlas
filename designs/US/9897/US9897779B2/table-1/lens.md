# Miniature camera lens, 3 elements, 0.564 mm, f/2.2

- lens: US9897779B2/table-1
- source: US9897779B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.564
- f_number: 2.2
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by APPLE INC. from the patent "Camera lens system with three lens
components". It has 3 elements and 5 aspheric surfaces. The focal length is 0.564 mm at f/2.2, with
a half field of 37.5 degrees.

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
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.079548 | 1.535 / 56.1 | element 1 |
| 2 | -1.55332 | 0.1 | air | asphere |
| 3 | -0.52395 | 0.244898 | 1.535 / 56.1 | element 2, asphere |
| 4 | -0.42801 | 0.1 | air | asphere |
| 5 | 0.30738 | 0.322474 | 1.535 / 56.1 | element 3, asphere |
| 6 | 0.39315 | 0.101956 | air | asphere |
| 7 | infinity | 0.11 | 1.517 / 64.2 |  |
| 8 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -95.705155 | 3.11858E+00 | -1.62181E+01 | 8.52881E+02 | 3.99015E+03 | 4.84899E+03 | -3.10112E+03 |
| 3 | 5.57792 | 7.06073E+00 | -1.13314E+02 | -7.96803E+01 | 8.09371E+03 | 4.78545E+03 | 0 |
| 4 | 1.226938 | -7.07465E+00 | 4.92155E+01 | -1.2115E+02 | -2.29816E+03 | -8.09035E+02 | 0 |
| 5 | -2.839956 | 1.03387E+00 | -4.75271E+00 | -2.21756E+01 | 3.86713E+01 | 2.11717E+01 | 0 |
| 6 | -0.71367 | -6.42737E-04 | -3.64121E+01 | -1.42529E+01 | 2.42787E+01 | 1.14039E+03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.5639 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
