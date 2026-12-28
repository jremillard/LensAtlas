# Miniature camera lens, 7 elements, 8.06 mm, f/2.4

- lens: US9146380B2/example-5
- source: US9146380B2
- example: Example 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.06
- f_number: 2.4
- half_field_deg: 36.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 7 elements and
14 aspheric surfaces. The focal length is 8.06 mm at f/2.4, with a half field of 36.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.519 | 1.23 | 1.5346 / 56.1 | element 1, asphere |
| 2 | -43.736 | -0.036 | air | asphere |
| 3 | infinity | 0.125 | air | stop |
| 4 | 47.676 | 0.299 | 1.6355 / 24 | element 2, asphere |
| 5 | 5.327 | 0.019 | air | asphere |
| 6 | 7.83 | 0.527 | 1.5346 / 56.1 | element 3, asphere |
| 7 | -42.991 | 0.915 | air | asphere |
| 8 | -3.638 | 0.513 | 1.6355 / 24 | element 4, asphere |
| 9 | -3.324 | 0.045 | air | asphere |
| 10 | -181.88 | 0.746 | 1.6355 / 24 | element 5, asphere |
| 11 | 12.169 | 0.424 | air | asphere |
| 12 | 6.735 | 1.213 | 1.5346 / 56.1 | element 6, asphere |
| 13 | 5.708 | 0.417 | air | asphere |
| 14 | 7.712 | 1.582 | 1.5346 / 56.1 | element 7, asphere |
| 15 | 4.566 | 0.44 | air | asphere |
| 16 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 17 | infinity | 0.927 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -3.738E-03 | -3.235E-04 | -2.525E-04 | -4.247E-06 | 1.297E-07 | 3.837E-07 | 1.477E-09 |
| 2 | 0 | 1.218E-02 | -1.414E-02 | 5.175E-03 | -9.562E-04 | 8.101E-05 | -1.787E-06 | -2.744E-07 |
| 4 | 0 | 1.407E-02 | -1.966E-02 | 7.903E-03 | -1.3E-03 | 6.905E-05 | -2.305E-06 | -5.934E-07 |
| 5 | 0 | 6.942E-03 | -1.262E-02 | 3.669E-03 | -2.792E-04 | -3.558E-05 | -1.217E-05 | 1.452E-06 |
| 6 | 0 | 1.235E-02 | -2.659E-03 | 1.161E-03 | -4.378E-05 | -1.366E-05 | -1.731E-06 | -1.449E-06 |
| 7 | 0 | -1.528E-03 | 2.305E-03 | 8.006E-04 | -4.974E-04 | 6.687E-05 | 5.972E-06 | -5.146E-06 |
| 8 | 0 | -1.613E-02 | 1.695E-03 | 3.172E-05 | -2.193E-04 | -4.379E-06 | 9.229E-07 | 1.197E-06 |
| 9 | 0 | -8.3E-03 | 1.732E-03 | 1.033E-04 | 1.298E-05 | -2.649E-05 | 1.111E-07 | 2.724E-06 |
| 10 | 0 | -7.175E-03 | -1.061E-03 | -7.978E-05 | 1.302E-06 | 1.01E-07 | 8.469E-07 | -3.287E-07 |
| 11 | 0 | -9.529E-03 | -7.676E-04 | 1.123E-04 | 1.626E-06 | 1.332E-07 | -4.887E-08 | -1.353E-09 |
| 12 | 0 | -1.194E-02 | -3.519E-04 | -7.16E-06 | 1.572E-06 | 4.095E-07 | 2.596E-08 | -4.119E-09 |
| 13 | 0 | -1.04E-02 | 4.246E-05 | 3.007E-06 | -4.262E-07 | 1.925E-08 | 1.185E-09 | -1.213E-10 |
| 14 | 0 | -1.973E-02 | 1.274E-03 | -2.276E-05 | -2.64E-07 | 1.481E-10 | 5.884E-11 | 1.155E-11 |
| 15 | -6.301 | -8.669E-03 | 4.496E-04 | -1.287E-05 | 1.473E-07 | 1.087E-08 | -5.094E-10 | 6.416E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.06 | mm | 0.0322 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
