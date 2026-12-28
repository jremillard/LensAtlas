# Miniature camera lens, 6 elements, 3.87 mm, f/2.24

- lens: US10203482B2/example-11
- source: US10203482B2
- example: Example 11, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.87
- f_number: 2.24
- half_field_deg: 38.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 3.87 mm at f/2.24, with a half field of 38.7 degrees.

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
- Half field: 38.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.255 | air | stop |
| 2 | 1.452 | 0.558 | 1.5443 / 55.86 | element 1, asphere |
| 3 | 6.829 | 0.054 | air | asphere |
| 4 | 5.661 | 0.223 | 1.6391 / 23.25 | element 2, asphere |
| 5 | 2.388 | 0.237 | air | asphere |
| 6 | 4.004 | 0.363 | 1.5348 / 55.66 | element 3, asphere |
| 7 | 9.272 | 0.356 | air | asphere |
| 8 | -25.515 | 0.32 | 1.6391 / 23.25 | element 4, asphere |
| 9 | 26.636 | 0.193 | air | asphere |
| 10 | 27.731 | 0.474 | 1.5348 / 55.66 | element 5, asphere |
| 11 | -1.446 | 0.05 | air | asphere |
| 12 | -415.425 | 0.551 | 1.5348 / 55.66 | element 6, asphere |
| 13 | 1.094 | 0.3 | air | asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.611 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -8.839E-03 | 4.225E-02 | -1.754E-01 | 2.666E-01 | -1.775E-01 | 0 | 0 |
| 3 | 0 | -3.026E-01 | 7.503E-01 | -8.651E-01 | 3.09E-01 | 0 | 0 | 0 |
| 4 | 0 | -4.602E-01 | 1.325E+00 | -1.595E+00 | 7.499E-01 | -4.687E-02 | 0 | 0 |
| 5 | 0 | -2.854E-01 | 8.818E-01 | -1.042E+00 | 6.962E-01 | -1.749E-01 | 0 | 0 |
| 6 | 0 | -2.248E-01 | 2.401E-01 | -3.28E-01 | 4.804E-01 | -2.219E-01 | 0 | 0 |
| 7 | 0 | -1.231E-01 | -3.201E-02 | 8.319E-02 | -4.154E-02 | 4.578E-02 | 0 | 0 |
| 8 | 0 | -9.911E-02 | -3.002E-02 | 1.033E-01 | -2.049E-01 | 1.905E-01 | -6.974E-02 | 0 |
| 9 | 0 | -1.954E-01 | 2.214E-01 | -3.637E-01 | 4.193E-01 | -2.617E-01 | 8.264E-02 | -1.056E-02 |
| 10 | 0 | 9.741E-03 | -2.372E-02 | -2.076E-02 | 7.222E-03 | 0 | 0 | 0 |
| 11 | -9.882 | 9.921E-02 | -1.971E-02 | -1.598E-02 | -6.482E-03 | 1.069E-02 | -3.455E-03 | 3.528E-04 |
| 12 | 0 | -1.497E-01 | 3.789E-02 | 2.203E-02 | -1.329E-02 | 2.526E-03 | -1.656E-04 | -3.921E-07 |
| 13 | -7.391 | -1.191E-01 | 6.798E-02 | -3.212E-02 | 9.925E-03 | -1.867E-03 | 1.922E-04 | -8.205E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.87 | mm | 0.0155 | printed | TABLE-US-00011 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.7 deg | 3.14 | mm | 0.0628 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
