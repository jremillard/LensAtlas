# Miniature camera lens, 5 elements, 2.93 mm, f/2.44

- lens: US9638837B2/example-3
- source: US9638837B2
- example: Example 3, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.93
- f_number: 2.44
- half_field_deg: 37.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens including a lens with
convex surfaces facing each of an object and an image side". It has 5 elements and 10 aspheric
surfaces. The focal length is 2.93 mm at f/2.44, with a half field of 37.6 degrees.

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
- Half field: 37.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.13 | air | stop |
| 2 | 1.112 | 0.363 | 1.544 / 55.57 | element 1, asphere |
| 3 | -8.037 | 0.024 | air | asphere |
| 4 | 8.252 | 0.23 | 1.635 / 23.97 | element 2, asphere |
| 5 | 1.421 | 0.215 | air | asphere |
| 6 | 13.123 | 0.289 | 1.544 / 55.57 | element 3, asphere |
| 7 | -7.101 | 0.26 | air | asphere |
| 8 | -1.79 | 0.269 | 1.544 / 55.57 | element 4, asphere |
| 9 | -1.948 | 0.281 | air | asphere |
| 10 | 1.467 | 0.54 | 1.535 / 56.16 | element 5, asphere |
| 11 | 1.018 | 0.19 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.528 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.82 | 1.546E-01 | -1.174E-01 | 5.35E-01 | -1.832E+00 | 6.917E-01 | 0 | 0 |
| 3 | 0 | 3.502E-01 | -8.411E-01 | -1.449E-01 | 1.278E+00 | -1.288E+00 | 0 | 0 |
| 4 | -82.87 | 2.954E-01 | -3.481E-01 | -9.16E-01 | 1.563E+00 | 1.43E+00 | -1.485E+00 | 0 |
| 5 | 0 | 4.459E-03 | 5.797E-01 | -9.623E-01 | 1.035E+00 | 5.311E-01 | -8.18E-01 | 0 |
| 6 | 81.59 | -2.059E-01 | 3.044E-01 | 2.54E-01 | 8.77E-01 | -1.413E+00 | 1.076E+00 | 0 |
| 7 | 60.88 | -2.05E-01 | 8.499E-02 | 1.632E-01 | -4.477E-01 | 7.227E-01 | 1.384E+00 | 0 |
| 8 | -0.4286 | 1.616E-01 | -7.691E-01 | 6.166E-01 | -4.091E-01 | -2.883E-01 | 3.314E-02 | -9.256E-01 |
| 9 | 1.163 | 3.392E-02 | 1.096E-01 | -1.851E-01 | 3.648E-02 | 2.362E-02 | 1.186E-02 | -2.775E-02 |
| 10 | -13.56 | -2.619E-01 | 1.13E-01 | -7.046E-03 | -5.748E-03 | -2.364E-03 | 2.25E-04 | 3.075E-04 |
| 11 | -5.698 | -1.646E-01 | 8.086E-02 | -3.211E-02 | 5.963E-03 | -1.548E-05 | -1.355E-04 | -4.675E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.93 | mm | 0.0117 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.85 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.6 deg | 2.3 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
