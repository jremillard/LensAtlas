# Miniature camera lens, 4 elements, 1.78 mm, f/2.44

- lens: US8941772B2/embodiment-6
- source: US8941772B2
- example: Embodiment 6, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.78
- f_number: 2.44
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Kantatsu Co., Ltd. from the patent "Imaging lens". It has 4 elements and
8 aspheric surfaces. The focal length is 1.78 mm at f/2.44.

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
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.507 | 0.277 | 1.5346 / 56.16 | element 1, asphere |
| 2 | 0.594 | 0.11 | air | asphere |
| 3 | 0.857 | 0.207 | 1.5346 / 56.16 | element 2, asphere |
| 4 | 1.165 | 0.192 | air | asphere |
| 5 | -1.725 | 0.363 | 1.5346 / 56.16 | element 3, asphere |
| 6 | -0.417 | 0.02 | air | asphere |
| 7 | -1.969 | 0.223 | 1.5346 / 56.16 | element 4, asphere |
| 8 | 0.701 | 0.15 | air | asphere |
| 9 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 10 | infinity | 0.341 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.9355 | 8.224E-01 | 5.696E+00 | -2.885E+01 | 2.376E+02 | 0 | 0 | 0 |
| 2 | 1.82 | -8.873E-01 | 9.455E+00 | -1.696E+02 | 1.032E+03 | 0 | 0 | 0 |
| 3 | -2.673 | -6.599E-02 | -3.034E-01 | -6.686E+01 | 3.728E+02 | 0 | 0 | 0 |
| 4 | 4.633 | 9.438E-02 | -2.144E+00 | -2.605E+01 | 7.152E+01 | -1.369E+02 | 0 | 0 |
| 5 | -4.833 | -6.442E-02 | 3.103E+00 | 5.603E+01 | -7.936E+02 | 4.579E+03 | -1.254E+04 | 1.292E+04 |
| 6 | -4.106 | -1.313E+00 | 8.23E+00 | -1.387E+01 | 9.499E+00 | 9.565E+01 | -3.857E+02 | 3.878E+02 |
| 7 | 0 | -6.242E-01 | 2.69E+00 | -2.486E+00 | -1.369E-01 | 1.515E-01 | 1.839E+00 | -1.218E+00 |
| 8 | -15.47 | -1.07E+00 | 2.669E+00 | -5.709E+00 | 8.121E+00 | -7.032E+00 | 2.976E+00 | -2.847E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.78 | mm | 0.00712 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
