# Miniature camera lens, 6 elements, 4.95 mm, f/2.3

- lens: US10678020B2/example-2
- source: US10678020B2
- example: Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.95
- f_number: 2.3
- half_field_deg: 18
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 4.95 mm at f/2.3, with a half field of 18 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 18.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.7664 | 0.9459 | 1.544 / 55.86 | element 1, asphere |
| 2 | -4.6298 | 0.04 | air | asphere |
| 3 | 132.2669 | 0.207 | 1.661 / 20.37 | element 2, asphere |
| 4 | 3.6 | 0.2 | air | stop, asphere |
| 5 | 19.4016 | 0.353 | 1.535 / 55.66 | element 3, asphere |
| 6 | 23.1966 | 0.7661 | air | asphere |
| 7 | -3.0188 | 0.2 | 1.544 / 55.86 | element 4, asphere |
| 8 | -36.0751 | 0.3146 | air | asphere |
| 9 | 14.7226 | 0.3929 | 1.661 / 20.37 | element 5, asphere |
| 10 | -10.5841 | 0.07 | air | asphere |
| 11 | -5.1637 | 0.4092 | 1.535 / 55.66 | element 6, asphere |
| 12 | 10.3467 | 0.0101 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.17 |  |
| 14 | infinity | 0.8201 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.673981 | 2.561807E-02 | -1.798525E-03 | -6.323963E-03 | 6.421201E-03 | -2.861167E-03 | 3.635463E-04 | 1.111327E-04 |
| 2 | -10.39706 | 2.100059E-02 | 1.18912E-01 | -2.627246E-01 | 3.008003E-01 | -2.004013E-01 | 7.354396E-02 | -1.113663E-02 |
| 3 | 0 | 2.009929E-02 | 2.263826E-01 | -3.683437E-01 | 2.93627E-01 | -1.347599E-01 | 3.584522E-02 | -1.891729E-03 |
| 4 | -2.25578 | 6.863143E-02 | 1.88209E-01 | -1.136512E-01 | -4.112625E-02 | -7.526646E-02 | 1.138011E-01 | 1.217154E-02 |
| 5 | 0 | 1.223477E-01 | 7.878561E-02 | -8.61087E-04 | -1.525601E-01 | 7.357719E-02 | 0 | 0 |
| 6 | 0 | 1.630633E-03 | 2.712095E-02 | -9.324054E-02 | 3.272471E-02 | -3.94935E-02 | 0 | 0 |
| 7 | 9.445614 | -2.453887E-01 | 5.011643E-01 | -1.955123E-01 | -3.622205E-01 | 1.446153E-01 | 0 | 0 |
| 8 | 98.99756 | -3.089982E-01 | 5.698387E-01 | -3.152821E-02 | -4.384057E-01 | 2.195515E-01 | 0 | 0 |
| 9 | 0 | -1.509476E-01 | -2.994024E-01 | 7.929772E-01 | -9.766976E-01 | 6.151242E-01 | -1.493452E-01 | 0 |
| 10 | 70.29153 | -5.823641E-02 | -3.057344E-01 | 5.116703E-01 | -3.924727E-01 | 1.538842E-01 | -2.21786E-02 | 0 |
| 11 | 8.042867 | -2.144608E-01 | 1.610133E-01 | 2.495302E-02 | -4.645761E-02 | 9.289631E-03 | 0 | 0 |
| 12 | 45.66465 | -2.314762E-01 | 2.232291E-01 | -1.475843E-01 | 5.30966E-02 | -8.808473E-03 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.95 | mm | 0.0198 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.97 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 18.0 deg | 1.66 | mm | 0.0332 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
