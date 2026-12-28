# Miniature camera lens, 5 elements, 3.83 mm, f/2.09

- lens: US10429616B2/example-5
- source: US10429616B2
- example: Example 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.83
- f_number: 2.09
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and
10 aspheric surfaces. The focal length is 3.83 mm at f/2.09, with a half field of 40 degrees.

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
- Half field: 40.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.2325 | air | stop |
| 2 | 1.58472 | 0.55993 | 1.544 / 55.86 | element 1, asphere |
| 3 | 7.18953 | 0.03498 | air | asphere |
| 4 | 3.38475 | 0.24 | 1.65 / 21.54 | element 2, asphere |
| 5 | 1.97547 | 0.29382 | air | asphere |
| 6 | 8.00259 | 0.47043 | 1.535 / 55.66 | element 3, asphere |
| 7 | -200 | 0.429 | air | asphere |
| 8 | -5.04379 | 0.625 | 1.535 / 55.66 | element 4, asphere |
| 9 | -1.0164 | 0.1124 | air | asphere |
| 10 | -3.648 | 0.73 | 1.535 / 55.66 | element 5, asphere |
| 11 | 1.38464 | 0.5 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.4486 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 1.462133E-02 | -8.100385E-02 | 1.527277E-01 | -1.114816E-01 | 0 | 0 | 0 |
| 3 | 0 | -3.520495E-01 | 9.956436E-01 | -1.227163E+00 | 4.819144E-01 | 0 | 0 | 0 |
| 4 | 0 | -4.558266E-01 | 1.285353E+00 | -1.569546E+00 | 6.480302E-01 | 0 | 0 | 0 |
| 5 | 0 | -1.917159E-01 | 5.232698E-01 | -5.328908E-01 | 2.230817E-01 | 0 | 0 | 0 |
| 6 | 0 | -1.416674E-01 | 9.210716E-02 | -1.419365E-01 | 1.704104E-01 | -2.772339E-02 | 0 | 0 |
| 7 | 0 | -7.419507E-02 | -9.551791E-02 | 1.570541E-01 | -1.806943E-01 | 9.38625E-02 | 0 | 0 |
| 8 | 0 | 3.972596E-02 | -1.933768E-01 | 3.265343E-01 | -3.962153E-01 | 2.765839E-01 | -1.047059E-01 | 1.69551E-02 |
| 9 | -4.95371 | -1.876714E-01 | 2.672734E-01 | -2.947786E-01 | 2.380602E-01 | -1.077455E-01 | 2.423403E-02 | -2.131588E-03 |
| 10 | 0 | -8.75203E-02 | 1.122953E-02 | 2.901561E-02 | -1.346353E-02 | 2.287431E-03 | -1.332263E-04 | -9.6203E-07 |
| 11 | -9.307535 | -7.903379E-02 | 3.552642E-02 | -1.28963E-02 | 3.063509E-03 | -4.58578E-04 | 3.82024E-05 | -1.316394E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.83 | mm | 0.0153 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.0 deg | 3.26 | mm | 0.0652 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
