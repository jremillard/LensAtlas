# Miniature camera lens, 7 elements, 7.36 mm, f/2.5

- lens: US9507125B2/example-10
- source: US9507125B2
- example: Example 10, TABLE-US-00010 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.36
- f_number: 2.5
- half_field_deg: 38.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 7 elements and
14 aspheric surfaces. The focal length is 7.36 mm at f/2.5, with a half field of 38.7 degrees.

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
- Half field: 38.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.082 | 0.546 | 1.5438 / 55.57 | element 1, asphere |
| 2 | -40.974 | 0.075 | air | asphere |
| 3 | infinity | 0.16 | air | stop |
| 4 | -6.249 | 0.441 | 1.5438 / 55.57 | element 2, asphere |
| 5 | -6.657 | 0.018 | air | asphere |
| 6 | 4.596 | 0.343 | 1.6349 / 23.97 | element 3, asphere |
| 7 | 2.641 | 0.257 | air | asphere |
| 8 | 5.491 | 0.548 | 1.5438 / 55.57 | element 4, asphere |
| 9 | -39.207 | 1.047 | air | asphere |
| 10 | -2.412 | 1.469 | 1.5438 / 55.57 | element 5, asphere |
| 11 | -2.404 | 0.02 | air | asphere |
| 12 | 6.345 | 1.568 | 1.5438 / 55.57 | element 6, asphere |
| 13 | 4.741 | 1.186 | air | asphere |
| 14 | -5.6141 | 0.794 | 1.6142 / 25.58 | element 7, asphere |
| 15 | -65.3607 | 0.25 | air | asphere |
| 16 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 17 | infinity | 0.638 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -7.9E-03 | -3.056E-03 | -3.141E-04 | 0 | 0 | 0 | 0 |
| 2 | 0 | -7.942E-03 | 2.148E-03 | 0 | 0 | 0 | 0 | 0 |
| 4 | 0 | 1.65E-02 | 1.728E-03 | 0 | 0 | 0 | 0 | 0 |
| 5 | 0 | 2.599E-03 | -1.64E-03 | -1.566E-03 | 4.313E-04 | 0 | 0 | 0 |
| 6 | -27.19 | -1.253E-02 | -2.547E-04 | 3.48E-04 | 8.883E-05 | 0 | 0 | 0 |
| 7 | -7.225 | -4.166E-03 | 1.597E-03 | 4.406E-04 | -1.358E-04 | 2.231E-05 | -7.263E-07 | 0 |
| 8 | 0 | -5.588E-03 | 9.647E-04 | 0 | 0 | 0 | 0 | 0 |
| 9 | 0 | 7.101E-03 | 8.746E-04 | 0 | 0 | 0 | 0 | 0 |
| 10 | 0 | 1.848E-02 | -1.959E-03 | 3.805E-04 | 0 | 0 | 0 | 0 |
| 11 | -0.7921 | -2.652E-03 | 5.219E-04 | -1.145E-04 | 0 | 0 | 0 | 0 |
| 12 | 0 | -1.829E-02 | 6.593E-04 | -7.584E-05 | 0 | 0 | 0 | 0 |
| 13 | 0 | -1.209E-02 | 4.187E-04 | -1.751E-05 | 6.682E-08 | 0 | 0 | 0 |
| 14 | 0 | 1.274E-03 | 9.132E-06 | 0 | 0 | 0 | 0 | 0 |
| 15 | 0 | -4.969E-03 | 1.683E-04 | -4.212E-07 | -1.586E-08 | -1.086E-09 | -1.717E-11 | 2.057E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.36 | mm | 0.0294 | printed | TABLE-US-00010 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.7 deg | 5.99 | mm | 0.12 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
