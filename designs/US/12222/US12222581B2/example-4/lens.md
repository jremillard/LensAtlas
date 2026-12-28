# Miniature camera lens, 5 elements, 3.71 mm, f/2

- lens: US12222581B2/example-4
- source: US12222581B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.71
- f_number: 2
- half_field_deg: 39.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by TOKYO VISIONARY OPTICS Co., Ltd. from the patent "Imaging lens". It has 5
elements and 10 aspheric surfaces. The focal length is 3.71 mm at f/2, with a half field of 39.3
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
- Half field: 39.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.36 | air | stop |
| 2 | 1.2257 | 0.6072 | 1.535 / 55.69 | element 1, asphere |
| 3 | 5.6229 | 0.053 | air | asphere |
| 4 | 11.1241 | 0.2 | 1.661 / 20.37 | element 2, asphere |
| 5 | 3.4255 | 0.3305 | air | asphere |
| 6 | -24.2005 | 0.4 | 1.614 / 25.59 | element 3, asphere |
| 7 | -35.3764 | 0.431 | air | asphere |
| 8 | -7.3933 | 0.477 | 1.535 / 55.69 | element 4, asphere |
| 9 | -1.3509 | 0.1968 | air | asphere |
| 10 | -6.8039 | 0.5091 | 1.535 / 55.69 | element 5, asphere |
| 11 | 1.4085 | 0.2 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.5759 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.644722 | 1.998997E-02 | 2.038249E-01 | -7.225588E-01 | 1.604142E+00 | -2.034835E+00 | 1.381998E+00 | -4.515097E-01 |
| 3 | -14.73892 | -4.81134E-02 | -1.137164E+00 | 6.461367E+00 | -1.687005E+01 | 2.391329E+01 | -1.792248E+01 | 5.547597E+00 |
| 4 | 33.13859 | -8.002167E-02 | -8.911405E-01 | 6.958445E+00 | -1.996043E+01 | 3.045276E+01 | -2.42522E+01 | 8.048227E+00 |
| 5 | 7.778026 | 6.901398E-03 | -3.17036E-01 | 3.999424E+00 | -1.335909E+01 | 2.416051E+01 | -2.28259E+01 | 9.765125E+00 |
| 6 | 6.421644 | -1.757343E-01 | -1.624627E-01 | 7.313763E-01 | -2.079541E+00 | 3.41466E+00 | -3.286241E+00 | 1.456672E+00 |
| 7 | -16.28317 | -1.454269E-01 | 1.278564E-01 | -6.571175E-01 | 1.655746E+00 | -2.22027E+00 | 1.561681E+00 | -4.325525E-01 |
| 8 | -90 | 5.130491E-02 | -2.514247E-01 | 1.491593E-01 | 2.340949E-01 | -5.852905E-01 | 5.265645E-01 | -2.346963E-01 |
| 9 | -5.729914 | -4.198275E-02 | -9.240765E-02 | 1.367761E-01 | -6.079051E-02 | 2.27908E-02 | -1.70111E-02 | 8.525327E-03 |
| 10 | 1.712568 | -2.845923E-01 | 9.318556E-02 | 1.06505E-01 | -9.938734E-02 | 3.743269E-02 | -7.643764E-03 | 8.598517E-04 |
| 11 | -8.915158 | -1.781813E-01 | 1.287571E-01 | -7.21833E-02 | 2.987495E-02 | -9.066304E-03 | 1.912349E-03 | -2.605403E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 5.155298E-02 | -4.449901E-03 |
| 9 | -1.965272E-03 | 1.678877E-04 |
| 10 | -4.715256E-05 | 8.12714E-07 |
| 11 | 2.036466E-05 | -6.845785E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.71 | mm | 0.0148 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.3 deg | 3.07 | mm | 0.0614 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
