# Miniature camera lens, 5 elements, 4.25 mm, f/2.3

- lens: US9798116B2/example-1
- source: US9798116B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.25
- f_number: 2.3
- half_field_deg: 35.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU., LTD. from the patent "Imaging lens composed of six optical
elements". It has 5 elements and 12 aspheric surfaces. The focal length is 4.25 mm at f/2.3, with a
half field of 35.4 degrees.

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
- Half field: 35.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.205 | air | stop |
| 2 | 1.858 | 0.539 | 1.544 / 55.57 | element 1, asphere |
| 3 | -90 | 0.071 | air | asphere |
| 4 | infinity | 0.2 | 1.535 / 55.66 | asphere |
| 5 | infinity | 0.021 | air | asphere |
| 6 | 2.762 | 0.2 | 1.635 / 23.97 | element 2, asphere |
| 7 | 1.568 | 0.449 | air | asphere |
| 8 | -49.915 | 0.363 | 1.544 / 55.57 | element 3, asphere |
| 9 | -2.607 | 0.378 | air | asphere |
| 10 | -0.878 | 0.417 | 1.614 / 25.58 | element 4, asphere |
| 11 | -1.196 | 0.1 | air | asphere |
| 12 | 2.778 | 1.157 | 1.544 / 55.57 | element 5, asphere |
| 13 | 1.906 | 0.28 | air | asphere |
| 14 | infinity | 0.3 | 1.563 / 51.3 |  |
| 15 | infinity | 0.785 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -2.57E-02 | 3.148E-02 | -6.597E-02 | -2.043E-02 | 8.918E-02 | -6.655E-02 | 0 |
| 3 | 0 | -8.669E-02 | 8.816E-02 | -8.687E-02 | -2.255E-02 | 4.768E-02 | -2.451E-02 | 0 |
| 4 | 0 | 1.921E-03 | -7.954E-03 | -6.724E-03 | -4.384E-04 | 0 | 0 | 0 |
| 5 | 0 | 5.299E-04 | 1.051E-02 | -6.687E-03 | -1.264E-02 | 0 | 0 | 0 |
| 6 | -41.56 | -1.206E-01 | 1.286E-01 | 3.982E-02 | -1.296E-01 | 3.503E-02 | 1.695E-02 | 0 |
| 7 | -10.68 | -1.362E-02 | 3.824E-02 | 1.35E-01 | -2.363E-01 | 1.51E-01 | -2.738E-02 | 0 |
| 8 | 0 | -1.076E-01 | -3.004E-02 | 3.611E-02 | -6.063E-03 | 1.702E-02 | 6.292E-02 | -4.209E-02 |
| 9 | 3.581 | -1.638E-02 | -4.221E-02 | 3.786E-02 | 4.558E-02 | -1.558E-03 | 6.163E-04 | 0 |
| 10 | -3.899 | -5.435E-02 | -1.49E-02 | 1.137E-01 | -4.709E-02 | -5.391E-03 | 3.333E-03 | -1.655E-04 |
| 11 | -0.8168 | 1.273E-01 | -4.88E-02 | 1.994E-02 | 1.099E-02 | -2.911E-03 | -2.719E-03 | 7.487E-04 |
| 12 | -24.76 | -1.233E-01 | 6.75E-02 | -4.172E-02 | 2.106E-02 | -5.895E-03 | 8.248E-04 | -4.592E-05 |
| 13 | -10.31 | -4.748E-02 | 1.762E-02 | -7.368E-03 | 2.149E-03 | -3.892E-04 | 3.848E-05 | -1.572E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.25 | mm | 0.017 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.26 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 35.4 deg | 3.06 | mm | 0.0612 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `bf` (calculated 1.24944): printed bf 1.26 is surface 13 to the image plane
  (0.28+0.3/1.563+0.785=1.257); the paraxial focus of the table is at 1.249.
