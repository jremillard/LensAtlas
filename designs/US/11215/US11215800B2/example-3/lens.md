# Miniature camera lens, 5 elements, 4.52 mm, f/2.1

- lens: US11215800B2/example-3
- source: US11215800B2
- example: Example 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.52
- f_number: 2.1
- half_field_deg: 39.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by TOKYO VISIONARY OPTICS CO., LTD. from the patent "Imaging lens". It has 5
elements and 12 aspheric surfaces. The focal length is 4.52 mm at f/2.1, with a half field of 39.2
degrees.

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
- Half field: 39.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.393 | air | stop |
| 2 | 1.5973 | 0.686 | 1.544 / 55.86 | element 1, asphere |
| 3 | 7.8452 | 0.09 | air | asphere |
| 4 | -42.1442 | 0.225 | 1.661 / 20.37 | element 2, asphere |
| 5 | 7.2386 | 0.411 | air | asphere |
| 6 | 13.7057 | 0.29 | 1.661 / 20.37 | element 3, asphere |
| 7 | 14.4391 | 0.45 | air | asphere |
| 8 | -5.0391 | 0.506 | 1.535 / 55.66 | element 4, asphere |
| 9 | -2.6193 | 0.195 | air | asphere |
| 10 | infinity | 0.391 | 1.614 / 25.58 | asphere |
| 11 | infinity | 0.201 | air | asphere |
| 12 | 3.1799 | 0.68 | 1.535 / 55.66 | element 5, asphere |
| 13 | 1.412 | 0.206 | air | asphere |
| 14 | infinity | 0.21 | 1.535 / 55.66 |  |
| 15 | infinity | 0.7142 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.08691488 | 2.900701E-04 | 1.767292E-02 | -4.280766E-02 | 4.429881E-02 | -2.299799E-02 | 0 | 0 |
| 3 | 0 | -5.590985E-02 | 3.731715E-02 | -2.695803E-02 | 2.424184E-02 | -2.401954E-02 | 6.655699E-03 | 0 |
| 4 | 0 | -3.174105E-02 | 1.128797E-01 | -3.168308E-02 | -3.370358E-02 | 4.835805E-02 | -1.260859E-02 | 0 |
| 5 | 7.166031 | 2.242605E-03 | 1.838752E-01 | -2.832551E-01 | 4.392181E-01 | -3.832186E-01 | 1.62096E-01 | 0 |
| 6 | -3.313131 | -1.562073E-01 | 1.749317E-01 | -7.270941E-01 | 1.559096E+00 | -1.950134E+00 | 1.288203E+00 | -3.421176E-01 |
| 7 | 0 | -1.258887E-01 | 1.080638E-01 | -3.290205E-01 | 5.304595E-01 | -4.832432E-01 | 2.419529E-01 | -4.898299E-02 |
| 8 | 2.451565 | -7.894265E-02 | 1.704029E-01 | -2.858814E-01 | 2.522628E-01 | -1.137403E-01 | 2.558375E-02 | -2.297868E-03 |
| 9 | -0.1690391 | -6.449782E-02 | 1.063921E-01 | -1.704048E-01 | 1.447889E-01 | -5.960988E-02 | 1.182025E-02 | -9.133721E-04 |
| 10 | 0 | 1.403757E-01 | -1.860364E-01 | 7.366264E-02 | -4.277695E-03 | -6.464707E-03 | 1.962869E-03 | -1.735741E-04 |
| 11 | 0 | 1.643637E-01 | -2.003133E-01 | 1.05909E-01 | -3.316423E-02 | 6.090484E-03 | -5.988586E-04 | 2.42858E-05 |
| 12 | -0.2421334 | -2.306327E-01 | 8.754783E-02 | -1.941706E-02 | 2.789525E-03 | -2.571735E-04 | 1.385126E-05 | -3.322408E-07 |
| 13 | -6.054585 | -9.648951E-02 | 3.690136E-02 | -1.021706E-02 | 1.924614E-03 | -2.270378E-04 | 1.466564E-05 | -3.887795E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.52 | mm | 0.0181 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.2 deg | 3.74 | mm | 0.0748 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `ih` (calculated 3.89863): the chief ray is totally reflected at surface 11
  above about 38.5 deg (program nan); an own trace reaches ih 3.74 near 38.4 deg, so the data agree
  with ih but not exactly with ω 39.2.
