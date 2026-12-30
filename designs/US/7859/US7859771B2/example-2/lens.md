# Miniature camera lens, 4 elements, 5.35 mm, f/2.3

- lens: US7859771B2/example-2
- source: US7859771B2
- example: Example 2, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.35
- f_number: 2.3
- half_field_deg: 34
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Hon Hai Precision Industry Co., Ltd. from the patent "Imaging module with
high resolution and compact size". It has 4 elements and 8 aspheric surfaces. The focal length is
5.35 mm at f/2.3, with a half field of 34 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.015 behind surface 2, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.191319 | 1.069028 | 1.531131 / 55.7539 | element 1, asphere |
| 2 | -9.30189 | 0.03 | air | asphere |
| 3 | 9.870309 | 0.3 | 1.631911 / 23.4152 | element 2, asphere |
| 4 | 2.900839 | 0.926426 | air | asphere |
| 5 | -2.39165 | 1.172785 | 1.54347 / 56.8 | element 3, asphere |
| 6 | -1.26949 | 0.03 | air | asphere |
| 7 | 11.26586 | 0.848696 | 1.514612 / 57.2 | element 4, asphere |
| 8 | 1.613242 | 1.56052 | air | asphere |
| 9 | infinity | 0.55 | 1.5168 / 64.167 |  |
| 10 | infinity | 0.15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.4883 | -1.1E-04 | 1.507E-03 | -8.88E-03 | 5.736E-03 | -2.82E-03 |
| 2 | 43.08576 | 2.0692E-02 | -6.393E-02 | 3.93E-02 | -1.441E-02 | 2.432E-03 |
| 3 | -49.2982 | 2.8161E-02 | -4.916E-02 | 1.995E-02 | -1.88E-03 | 5.01E-04 |
| 4 | 0.678874 | 1.2905E-02 | 1.1324E-02 | -1.302E-02 | 8.676E-03 | -6.4E-04 |
| 5 | -6.54626 | -6.647E-02 | 1.1167E-02 | -4.59E-03 | 7.833E-03 | -2.91E-03 |
| 6 | -1.18536 | 4.4177E-02 | -2.335E-02 | 3.699E-03 | 1.794E-03 | -4.4E-04 |
| 7 | -1157.86 | -3.476E-02 | 5.819E-03 | -1.2E-04 | -1.3E-04 | 9.03E-06 |
| 8 | -8.30334 | -3.358E-02 | 6.455E-03 | -1.13E-03 | 1.06E-04 | -4.75E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.35 | mm | 0.0214 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
