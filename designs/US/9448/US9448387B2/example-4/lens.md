# Miniature camera lens, 6 elements, 4.81 mm, f/2.4

- lens: US9448387B2/example-4
- source: US9448387B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.81
- f_number: 2.4
- half_field_deg: 35.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 4.81 mm at f/2.4, with a half field of 35.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.003 | 0.467 | 1.5346 / 56.1 | element 1, asphere |
| 2 | -3.11 | 0.054 | air | stop, asphere |
| 3 | -3.109 | 0.536 | 1.5346 / 56.1 | element 2, asphere |
| 4 | -2.013 | 0.037 | air | asphere |
| 5 | -5.259 | 0.263 | 1.6355 / 24 | element 3, asphere |
| 6 | 11.775 | 1.52 | air | asphere |
| 7 | -4.054 | 0.6 | 1.6142 / 26 | element 4, asphere |
| 8 | -2.156 | 0.05 | air | asphere |
| 9 | 2.732 | 0.403 | 1.5346 / 56.1 | element 5, asphere |
| 10 | 2.446 | 0.561 | air | asphere |
| 11 | -4.624 | 0.299 | 1.5346 / 56.1 | element 6, asphere |
| 12 | 3.817 | 0.1 | air | asphere |
| 13 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.749 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -6.785E-02 | -2.546E-02 | -5.158E-02 | 2.913E-02 | 1.851E-02 | -3.233E-03 | -6.237E-03 |
| 2 | 0 | -4.128E-02 | 2.09E-02 | -2.933E-02 | 1.718E-02 | 3.764E-02 | -4.577E-02 | 1.311E-02 |
| 3 | 0 | 4.816E-02 | 1.829E-03 | 4.29E-02 | -5.132E-02 | 2.01E-02 | -7.058E-03 | -9.97E-05 |
| 4 | 0 | 4.722E-02 | -5.688E-02 | 1.907E-02 | 4.455E-03 | -1.312E-03 | -4.132E-04 | -1.302E-03 |
| 5 | 0 | -7.379E-02 | 2.892E-02 | 1.504E-02 | -1.198E-03 | 1.372E-02 | -1.442E-02 | 3.305E-03 |
| 6 | 0 | -8.338E-02 | 4.79E-02 | 1.388E-03 | 4.645E-04 | -8.286E-03 | 6.082E-03 | -1.545E-03 |
| 7 | 0 | 9.206E-03 | -9.21E-02 | 1.03E-01 | -5.866E-02 | 6.35E-03 | 4.505E-03 | -9.761E-04 |
| 8 | 0 | -2.031E-02 | 2.042E-02 | -1.129E-02 | 2.128E-03 | -8.758E-04 | 1.371E-04 | 5.36E-05 |
| 9 | 0 | -1.44E-01 | 6.84E-02 | -3.271E-02 | 7.023E-03 | -5.822E-04 | 2.376E-05 | -8.656E-06 |
| 10 | 0 | -1.131E-01 | 2.256E-02 | -8.356E-03 | 1.036E-03 | 2.169E-04 | -5.279E-05 | 2.337E-06 |
| 11 | 0 | -6.799E-02 | 1.453E-02 | 1.346E-04 | 2.693E-05 | -5.759E-05 | 6.511E-06 | -1.691E-07 |
| 12 | 0 | -8.5E-02 | 2.551E-02 | -3.947E-03 | 2.234E-04 | 9.589E-06 | -1.807E-06 | 6.41E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.81 | mm | 0.0192 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
