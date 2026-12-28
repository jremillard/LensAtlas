# Miniature camera lens, 4 elements, 4.39 mm, f/2.8

- lens: US8730594B2/table-2
- source: US8730594B2
- example: Table 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.39
- f_number: 2.8
- half_field_deg: 32.98
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Kantatsu Co., Ltd. from the patent "Image pickup lens for solid-state
image pickup element". It has 4 elements and 8 aspheric surfaces. The focal length is 4.39 mm at
f/2.8, with a half field of 32.98 degrees.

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
| 1 | 1.375232 | 0.6450167 | 1.52512 / 56.2669 | element 1, stop, asphere |
| 2 | -6.060523 | 0.04 | air | asphere |
| 3 | -10.8074 | 0.3 | 1.61422 / 25.5765 | element 2, asphere |
| 4 | 2.654898 | 0.7842902 | air | asphere |
| 5 | -1.555308 | 0.6924621 | 1.544135 / 55.9763 | element 3, asphere |
| 6 | -1.027475 | 0.0766941 | air | asphere |
| 7 | -800 | 0.7638432 | 1.52512 / 56.2669 | element 4, asphere |
| 8 | 1.878875 | 0.5 | air | asphere |
| 9 | infinity | 0.3 | 1.516798 / 64.1983 |  |
| 10 | infinity | 0.8525338 | air | conic, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -7.64E-03 | -4.013E-03 | -1.0776E-01 | 2.049069E-01 | -2.43023E-01 | 0 | 0 |
| 2 | 0 | 1.451231E-01 | -4.1024E-01 | 1.419555E-01 | 3.140697E-01 | -4.27157E-01 | 1.001246E-01 | 0 |
| 3 | 0 | 2.260983E-01 | -4.7153E-01 | 3.222643E-01 | 2.656138E-01 | -6.87565E-01 | 8.087303E-01 | -4.44821E-01 |
| 4 | 6.006092 | 1.173338E-01 | -7.9198E-02 | -5.8889E-02 | 4.340439E-01 | -3.17682E-01 | 1.784135E-01 | -2.23889E-01 |
| 5 | 0 | -2.1877E-02 | -1.67251E-01 | 1.293524E-01 | 6.42069E-02 | -3.8812E-02 | -1.70191E-01 | 3.24237E-02 |
| 6 | -0.687831 | 1.032069E-01 | -1.00954E-01 | 7.23282E-02 | 9.9194E-03 | -1.6158E-02 | 0 | 0 |
| 7 | 0 | -1.0929E-01 | 8.53168E-02 | -3.1043E-02 | 4.4879E-03 | 6.342E-04 | -3.64E-04 | 4.156E-05 |
| 8 | -12.10104 | -8.6496E-02 | 4.30877E-02 | -1.8903E-02 | 5.4503E-03 | -9.49E-04 | 8.892E-05 | -3.63E-06 |
| 10 | 0.1419555 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.39 | mm | 0.0176 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
