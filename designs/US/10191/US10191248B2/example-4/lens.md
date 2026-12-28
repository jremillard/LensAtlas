# Miniature camera lens, 7 elements, 7.07 mm, f/2.08

- lens: US10191248B2/example-4
- source: US10191248B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.07
- f_number: 2.08
- half_field_deg: 35.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 7 elements and
14 aspheric surfaces. The focal length is 7.07 mm at f/2.08, with a half field of 35.5 degrees.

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
- Half field: 35.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.503 | air | stop |
| 2 | 3.073 | 1.267 | 1.5438 / 55.57 | element 1, asphere |
| 3 | 22.871 | 0.34 | air | asphere |
| 4 | -10.326 | 0.26 | 1.6391 / 23.25 | element 2, asphere |
| 5 | 17.895 | 0.386 | air | asphere |
| 6 | 9.119 | 0.424 | 1.5348 / 55.66 | element 3, asphere |
| 7 | -31.044 | 0.175 | air | asphere |
| 8 | -236.297 | 0.545 | 1.5348 / 55.66 | element 4, asphere |
| 9 | 35.694 | 0.883 | air | asphere |
| 10 | -9.388 | 0.688 | 1.5438 / 55.57 | element 5, asphere |
| 11 | -2.967 | 0.03 | air | asphere |
| 12 | -20.276 | 1.15 | 1.6142 / 25.58 | element 6, asphere |
| 13 | -264.821 | 0.836 | air | asphere |
| 14 | -119.618 | 0.651 | 1.5348 / 55.66 | element 7, asphere |
| 15 | 3.022 | 0.34 | air | asphere |
| 16 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 17 | infinity | 0.631 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 2.812E-04 | -1.297E-05 | 1.45E-04 | -5.933E-05 | 0 | 0 | 0 |
| 3 | 0 | 4.073E-03 | -5.89E-04 | -5.893E-04 | -4.393E-05 | 0 | 0 | 0 |
| 4 | 0 | 3.229E-02 | -1.288E-02 | 2.54E-03 | -3.411E-04 | 0 | 0 | 0 |
| 5 | 0 | 2.923E-02 | -1.199E-02 | 3.062E-03 | -2.729E-04 | 0 | 0 | 0 |
| 6 | 0 | -8.377E-03 | -3.358E-03 | 2.511E-04 | 5.484E-05 | 0 | 0 | 0 |
| 7 | 0 | -2.6E-03 | -2.397E-03 | 1.666E-04 | 9.113E-05 | 0 | 0 | 0 |
| 8 | 0 | -8.781E-03 | -1.457E-04 | 7.783E-05 | 0 | 0 | 0 | 0 |
| 9 | 0 | -1.142E-02 | -3.945E-04 | -1.944E-04 | 0 | 0 | 0 | 0 |
| 10 | 0 | -5.936E-03 | 3.391E-03 | -9.977E-04 | 6.473E-05 | 0 | 0 | 0 |
| 11 | -2.471 | 1.218E-03 | 1.616E-03 | -6.517E-04 | 5.661E-05 | 0 | 0 | 0 |
| 12 | 0 | 4.643E-03 | -6.9E-04 | -9.624E-04 | 3.045E-04 | -4.164E-05 | 2.097E-06 | 0 |
| 13 | 0 | 4.069E-03 | -4.052E-03 | 8.739E-04 | -1.136E-04 | 8.695E-06 | -3.76E-07 | 7.528E-09 |
| 14 | 0 | -2.814E-02 | 8.469E-04 | 3.958E-04 | -5.176E-05 | 2.678E-06 | -5.547E-08 | 1.932E-10 |
| 15 | -6.051 | -1.968E-02 | 2.597E-03 | -2.406E-04 | 1.426E-05 | -4.678E-07 | 6.364E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.07 | mm | 0.0283 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 35.5 deg | 5.06 | mm | 0.101 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
