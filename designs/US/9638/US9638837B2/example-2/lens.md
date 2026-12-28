# Miniature camera lens, 5 elements, 2.94 mm, f/2.45

- lens: US9638837B2/example-2
- source: US9638837B2
- example: Example 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.94
- f_number: 2.45
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens including a lens with
convex surfaces facing each of an object and an image side". It has 5 elements and 10 aspheric
surfaces. The focal length is 2.94 mm at f/2.45, with a half field of 37.5 degrees.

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
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.13 | air | stop |
| 2 | 1.114 | 0.36 | 1.544 / 55.57 | element 1, asphere |
| 3 | -8.285 | 0.024 | air | asphere |
| 4 | 8.421 | 0.23 | 1.635 / 23.97 | element 2, asphere |
| 5 | 1.4 | 0.215 | air | asphere |
| 6 | 8.294 | 0.282 | 1.544 / 55.57 | element 3, asphere |
| 7 | -6.616 | 0.263 | air | asphere |
| 8 | -1.771 | 0.272 | 1.544 / 55.57 | element 4, asphere |
| 9 | -1.966 | 0.287 | air | asphere |
| 10 | 1.561 | 0.54 | 1.535 / 56.16 | element 5, asphere |
| 11 | 1.0247 | 0.18 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.523 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.833 | 1.536E-01 | -1.202E-01 | 5.299E-01 | -1.836E+00 | 7.104E-01 | 0 | 0 |
| 3 | 0 | 3.515E-01 | -8.398E-01 | -1.431E-01 | 1.277E+00 | -1.318E+00 | 0 | 0 |
| 4 | -91.53 | 2.937E-01 | -3.507E-01 | -9.248E-01 | 1.537E+00 | 1.389E+00 | -1.427E+00 | 0 |
| 5 | 0 | 3.915E-03 | 5.71E-01 | -9.806E-01 | 1.012E+00 | 4.396E-01 | -1.301E+00 | 0 |
| 6 | 85.01 | -2.085E-01 | 3.019E-01 | 2.411E-01 | 8.279E-01 | -1.542E+00 | 8.343E-01 | 0 |
| 7 | 59.51 | -2.034E-01 | 8.271E-02 | 1.645E-01 | -4.388E-01 | 7.403E-01 | 1.414E+00 | 0 |
| 8 | -0.4781 | 1.602E-01 | -7.586E-01 | 6.248E-01 | -4.188E-01 | -2.881E-01 | 6.192E-02 | -8.097E-01 |
| 9 | 1.007 | 4.013E-02 | 1.137E-01 | -1.831E-01 | 3.814E-02 | 2.579E-02 | 1.484E-02 | -2.438E-02 |
| 10 | -16.57 | -2.696E-01 | 1.116E-01 | -7.084E-03 | -5.749E-03 | -2.362E-03 | 2.36E-04 | 3.235E-04 |
| 11 | -6.059 | -1.62E-01 | 8.049E-02 | -3.218E-02 | 5.902E-03 | -3.198E-05 | -1.356E-04 | 1.194E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.94 | mm | 0.0118 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.85 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.5 deg | 2.3 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `bf` (calculated 0.830905): printed bf 0.85 vs 0.841 from the table spacings
  (which give TLA 3.31) and 0.831 paraxially.
