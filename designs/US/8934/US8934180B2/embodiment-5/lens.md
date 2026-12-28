# Miniature camera lens, 5 elements, 1.95 mm, f/2.2

- lens: US8934180B2/embodiment-5
- source: US8934180B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.95
- f_number: 2.2
- half_field_deg: 41.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Image capturing lens system".
It has 5 elements and 10 aspheric surfaces. The focal length is 1.95 mm at f/2.2, with a half field
of 41.6 degrees.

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
- Half field: 41.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.033 | air | stop |
| 2 | 1.525 | 0.386 | 1.544 / 55.9 | element 1, asphere |
| 3 | -8.582 | 0.126 | air | asphere |
| 4 | -5.792 | 0.371 | 1.544 / 55.9 | element 2, asphere |
| 5 | -1.705 | 0.124 | air | asphere |
| 6 | -0.756 | 0.235 | 1.64 / 23.3 | element 3, asphere |
| 7 | -1.855 | 0.1 | air | asphere |
| 8 | 11.388 | 0.372 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.683 | 0.03 | air | asphere |
| 10 | 0.751 | 0.4 | 1.544 / 55.9 | element 5, asphere |
| 11 | 0.519 | 0.45 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.164 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -6.3759 | 7.3145E-02 | -8.1882E-01 | 1.4701E+00 | -8.3775E+00 | 6.0383E-01 | -2.4284E+00 | 0 |
| 3 | -1 | -5.6635E-01 | -9.9107E-01 | 6.1919E-01 | -1.682E+00 | -5.2268E+00 | 4.5644E+00 | 0 |
| 4 | 42.131 | -6.4812E-01 | 1.8318E-01 | -7.9932E+00 | 2.9895E+01 | -6.1855E+01 | 5.1032E+01 | 0 |
| 5 | -29.402 | -1.1576E+00 | 3.198E-01 | -3.1887E-01 | 7.9343E-01 | 3.3108E-01 | -1.0333E+00 | 0 |
| 6 | -1.4645 | -1.0988E+00 | 1.8334E+00 | -1.1691E+00 | 6.8117E+00 | -1.3033E+01 | 8.2767E+00 | 0 |
| 7 | -2.0698 | -7.393E-01 | 1.2322E+00 | -1.1999E-01 | -3.7829E-01 | 3.3982E-01 | 9.0467E-02 | 0 |
| 8 | -50 | 1.1857E+00 | -4.0424E+00 | 8.7039E+00 | -1.2478E+01 | 9.8189E+00 | -3.2394E+00 | 0 |
| 9 | -0.42359 | 1.3545E+00 | -1.6096E+00 | 5.7426E-01 | 3.4706E-01 | -4.0731E-01 | 1.3874E-01 | -1.5753E-02 |
| 10 | -1.5493 | -9.2564E-01 | 1.0721E+00 | -1.022E+00 | 6.2624E-01 | -2.1394E-01 | 3.9632E-02 | -3.8746E-03 |
| 11 | -3.2294 | -3.3556E-01 | 3.1934E-01 | -2.6151E-01 | 1.3098E-01 | -3.9025E-02 | 6.2807E-03 | -4.0416E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.95 | mm | 0.0078 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.41 | mm | 0.0193 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.3 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -2.18 | mm | 0.0174 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.72 | mm | 0.0218 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -7.83 | mm | 0.0626 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
