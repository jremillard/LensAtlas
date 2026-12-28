# Miniature camera lens, 4 elements, 4.65 mm, f/2.85

- lens: US8730594B2/table-3
- source: US8730594B2
- example: Table 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.65
- f_number: 2.85
- half_field_deg: 31.63
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Kantatsu Co., Ltd. from the patent "Image pickup lens for solid-state
image pickup element". It has 4 elements and 8 aspheric surfaces. The focal length is 4.65 mm at
f/2.85, with a half field of 31.63 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.63 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.3095 | 0.633 | 1.5346 / 56.2 | element 1, stop, asphere |
| 2 | -19.7311 | 0.039 | air | asphere |
| 3 | -50 | 0.3 | 1.6142 / 25.6 | element 2, asphere |
| 4 | 2.5132 | 0.856 | air | asphere |
| 5 | -1.0739 | 0.388 | 1.5441 / 56 | element 3, asphere |
| 6 | -0.9429 | 0.03 | air | asphere |
| 7 | -95 | 0.903 | 1.5346 / 56.2 | element 4, asphere |
| 8 | 3.027 | 0.96 | air | asphere |
| 9 | infinity | 0.2 | 1.5168 / 64.2 |  |
| 10 | infinity | 0.607483722 | air | conic, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -8.786E-03 | 3.879E-02 | -2.096E-01 | 3.845E-01 | -3.291E-01 | 0 | 0 |
| 2 | 0 | 5.58E-02 | -1.608E-01 | -3.442E-02 | 6.956E-02 | -1.361E-01 | 9.906E-02 | 0 |
| 3 | 0 | 1.228E-01 | -2.021E-01 | 3.262E-02 | 1.796E-01 | -5.564E-01 | 7.903E-01 | -2.849E-01 |
| 4 | -4.234 | 1.741E-01 | 2.556E-02 | -1.799E-01 | 5.624E-01 | -3.864E-01 | -1.414E-01 | 5.274E-01 |
| 5 | 0 | 1.805E-01 | -1.446E-01 | 4.994E-01 | 1.596E-01 | -2.511E+00 | 3.589E+00 | -1.725E+00 |
| 6 | -3.137 | -9.122E-02 | 1.526E-01 | 1.709E-02 | -9.295E-02 | 2.856E-02 | 0 | 0 |
| 7 | 0 | -1.083E-02 | 2.998E-03 | -1.529E-02 | 1.985E-02 | -1.053E-02 | 2.437E-03 | -2.052E-04 |
| 8 | -37.29 | -7.49E-02 | 2.594E-02 | -7.823E-03 | 2.068E-04 | 5.297E-04 | -1.282E-04 | 8.08E-06 |
| 10 | -0.03442 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.65 | mm | 0.0186 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  aspheric terms.
