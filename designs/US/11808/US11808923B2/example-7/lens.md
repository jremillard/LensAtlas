# Miniature camera lens, 7 elements, 7.52 mm, f/2.6

- lens: US11808923B2/example-7
- source: US11808923B2
- example: Example 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.52
- f_number: 2.6
- half_field_deg: 38.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by TOKYO VISIONARY OPTICS CO., LTD. from the patent "Imaging lens". It has 7
elements and 14 aspheric surfaces. The focal length is 7.52 mm at f/2.6, with a half field of 38.1
degrees.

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
- Half field: 38.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.305 | 0.526 | 1.5438 / 55.57 | element 1, asphere |
| 2 | -16.781 | 0.021 | air | asphere |
| 3 | infinity | 0.203 | air | stop |
| 4 | -6.885 | 0.527 | 1.5438 / 55.57 | element 2, asphere |
| 5 | -4.675 | 0.018 | air | asphere |
| 6 | 5.866 | 0.409 | 1.6349 / 23.97 | element 3, asphere |
| 7 | 3.438 | 0.378 | air | asphere |
| 8 | 22.701 | 0.675 | 1.6142 / 25.58 | element 4, asphere |
| 9 | 20 | 1.004 | air | asphere |
| 10 | -3.416 | 0.973 | 1.5438 / 55.57 | element 5, asphere |
| 11 | -2.536 | 0.02 | air | asphere |
| 12 | 5.741 | 1.503 | 1.5438 / 55.57 | element 6, asphere |
| 13 | 4.538 | 1.124 | air | asphere |
| 14 | -45.2955 | 1.118 | 1.6142 / 25.58 | element 7, asphere |
| 15 | 7.7347 | 0.3 | air | asphere |
| 16 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 17 | infinity | 0.82 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -9.203E-03 | -2.696E-03 | -2.373E-04 | 0 | 0 | 0 | 0 |
| 2 | 0 | -6.526E-03 | 1.268E-04 | 0 | 0 | 0 | 0 | 0 |
| 4 | 0 | 9.043E-03 | -1.742E-04 | 0 | 0 | 0 | 0 | 0 |
| 5 | 0 | 9.874E-05 | -1.023E-03 | -1.017E-03 | 2.804E-04 | 0 | 0 | 0 |
| 6 | -30.56 | -8.557E-03 | -1.214E-03 | -2.494E-05 | 1.964E-04 | 0 | 0 | 0 |
| 7 | -7.657 | -3.065E-03 | 1.216E-03 | 1.572E-05 | -1.073E-04 | 5.115E-05 | -3.527E-06 | 0 |
| 8 | 0 | -1.207E-03 | 2.024E-03 | 0 | 0 | 0 | 0 | 0 |
| 9 | 0 | 3.404E-03 | 8.983E-04 | 0 | 0 | 0 | 0 | 0 |
| 10 | 0 | 1.715E-02 | -8.771E-04 | 6.933E-06 | 0 | 0 | 0 | 0 |
| 11 | -1.075 | 4.304E-04 | 4.437E-04 | -7.997E-05 | 0 | 0 | 0 | 0 |
| 12 | 0 | -1.416E-02 | 5.651E-04 | -3.859E-05 | 0 | 0 | 0 | 0 |
| 13 | 0 | -1.21E-02 | 3.585E-04 | -1.313E-05 | -6.078E-08 | 0 | 0 | 0 |
| 14 | 0 | -6.414E-03 | 1.754E-04 | 0 | 0 | 0 | 0 | 0 |
| 15 | 0 | -8.982E-03 | 2.93E-04 | -3.262E-06 | -1.744E-07 | 5.456E-09 | 1.177E-10 | -4.877E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.52 | mm | 0.0301 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.1 deg | 5.99 | mm | 0.12 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Corrected on 2026-12-30: the index of surface 8 is 1.6142; the patent prints 1.5438. US9507125B2
  prints the same lens with 1.6142. Only then does the printed focal length 7.52 come out (7.520
  instead of 7.507), and the light spots are half as large.
- Corrected on 2026-12-30: the Abbe number of surface 8 is 25.58; the patent prints 55.57.
  US9507125B2 prints the same lens with 25.58. The two numbers belong to one plastic, see the index
  of the same surface.
