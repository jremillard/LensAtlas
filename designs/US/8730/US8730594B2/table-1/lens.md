# Miniature camera lens, 4 elements, 4.39 mm, f/2.8

- lens: US8730594B2/table-1
- source: US8730594B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.39
- f_number: 2.8
- half_field_deg: 32.982
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Kantatsu Co., Ltd. from the patent "Image pickup lens for solid-state
image pickup element". It has 4 elements and 8 aspheric surfaces. The focal length is 4.39 mm at
f/2.8.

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
- Half field: 32.982 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.375232 | 0.645017 | 1.52512 / 56.2669 | element 1, stop, asphere |
| 2 | -6.06052 | 0.04 | air | asphere |
| 3 | -10.8074 | 0.3 | 1.61422 / 25.5765 | element 2, asphere |
| 4 | 2.654898 | 0.78429 | air | asphere |
| 5 | -1.55531 | 0.692462 | 1.544135 / 55.9763 | element 3, asphere |
| 6 | -1.02748 | 0.076694 | air | asphere |
| 7 | -800 | 0.763843 | 1.52512 / 56.2669 | element 4, asphere |
| 8 | 1.878875 | 0.5 | air | asphere |
| 9 | infinity | 0.3 | 1.516798 / 64.1983 |  |
| 10 | infinity | 0.852534 | air | conic, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -7.64E-03 | -4.01E-03 | -1.0776E-01 | 2.04907E-01 | -2.4302E-01 | 0 | 0 |
| 2 | 0 | 1.45123E-01 | -4.1024E-01 | 1.41955E-01 | 3.1407E-01 | -4.2716E-01 | 0 | 0 |
| 3 | 0 | 2.26098E-01 | -4.7153E-01 | 3.22264E-01 | 2.65614E-01 | -6.8757E-01 | 0 | 0 |
| 4 | 6.006 | 1.17334E-01 | -7.92E-02 | -5.889E-02 | 4.34044E-01 | -3.1768E-01 | 0 | 0 |
| 5 | 0 | -2.188E-02 | -1.6725E-01 | 1.29352E-01 | 6.4207E-02 | -3.881E-02 | 0 | 0 |
| 6 | -0.68783 | 1.03207E-01 | -1.0095E-01 | 7.2328E-02 | 9.919E-03 | -1.616E-02 | 0 | 0 |
| 7 | 0 | -1.0929E-01 | 8.5317E-02 | -3.104E-02 | 4.488E-03 | 6.34E-04 | -3.6E-04 | 4.16E-05 |
| 8 | -12.101 | -8.65E-02 | 4.3088E-02 | -1.89E-02 | 5.45E-03 | -9.5E-04 | 8.89E-05 | -3.6E-06 |
| 10 | 0.141955 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.39 | mm | 0.0176 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number.
- No half field is printed for this table. A14 and A16 of surfaces 2 to 5 are printed as 0, unlike
  the otherwise equal table headed TABLE 5, which may be an omission in the patent.
- The focus on the axis is not sharp with the printed numbers and F-number. A number may be
  misprinted in the patent.
- Field: the text prints this angle.
