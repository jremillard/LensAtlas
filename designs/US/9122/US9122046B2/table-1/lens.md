# Miniature camera lens, 5 elements, 3.828 mm, f/2.05

- lens: US9122046B2/table-1
- source: US9122046B2
- example: Table 1, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.828
- f_number: 2.05
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by SINTAI OPTICAL (SHENZHEN) CO., LTD. from the patent "Imaging lens". It
has 5 elements and 10 aspheric surfaces. The focal length is 3.828 mm at f/2.05.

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
| 1 | 1.602276 | 0.72395 | 1.5146 / 56.9635 | element 1, asphere |
| 2 | -9.520312 | 0.02 | air | asphere |
| 3 | 3.413151 | 0.2 | 1.6332 / 23.4299 | element 2, asphere |
| 4 | 1.534034 | 0.8288442 | air | asphere |
| 5 | -2.919626 | 0.7927069 | 1.5441 / 56.0936 | element 3, asphere |
| 6 | -0.9711592 | 0.02 | air | asphere |
| 7 | -13.95642 | 0.3 | 1.5146 / 56.9635 | element 4, asphere |
| 8 | 1.192398 | 0.15 | air | asphere |
| 9 | 0.8331096 | 0.3631507 | 1.5441 / 56.0936 | element 5, asphere |
| 10 | 0.8761158 | 0.35 | air | asphere |
| 11 | infinity | 0.3 | 1.5231 / 54.49 |  |
| 12 | infinity | 0.751086193 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.8954916 | 2.42E-02 | 1.422E-02 | -1.076E-02 | -5.565E-02 | 1.20613E-01 | -9.932E-02 | 1.6345E-02 |
| 2 | -231.1665 | 6.0716E-02 | -1.2713E-01 | 2.6144E-02 | -1.89E-03 | -3.671E-02 | 6.1038E-02 | -3.514E-02 |
| 3 | -27.63517 | 3.6591E-02 | -2.609E-02 | -1.1023E-01 | 1.2853E-02 | 1.13169E-01 | -4.93E-02 | -5.25E-03 |
| 4 | -7.79272 | 1.2838E-01 | -2.939E-02 | -2.248E-02 | 9.826E-03 | 9.093E-03 | 5.6806E-02 | -3.74E-02 |
| 5 | 5.8213 | -1.2136E-01 | 9.1335E-02 | -6.001E-02 | 5.6711E-02 | 1.9083E-02 | -3.535E-02 | 1.1662E-02 |
| 6 | -1.602019 | 2.1713E-02 | -5.982E-02 | 2.0687E-02 | 7.709E-03 | 1.604E-03 | -1.53E-03 | -3.1E-04 |
| 7 | 0 | 2.1932E-02 | -6.4E-04 | -7.6E-04 | 1.41E-04 | 0 | 0 | 0 |
| 8 | -8.585397 | -2.242E-02 | 2.98E-04 | 6.21E-04 | 0 | 0 | 0 | 0 |
| 9 | -4.783519 | -5.717E-02 | 2.523E-03 | 6.47E-04 | 0 | 0 | 0 | 0 |
| 10 | -4.821969 | -6.418E-02 | 6.998E-03 | -6.9E-04 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.828 | mm | 0.0153 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
