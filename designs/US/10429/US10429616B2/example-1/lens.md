# Miniature camera lens, 5 elements, 4 mm, f/2.19

- lens: US10429616B2/example-1
- source: US10429616B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4
- f_number: 2.19
- half_field_deg: 38.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and
10 aspheric surfaces. The focal length is 4 mm at f/2.19, with a half field of 38.8 degrees.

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
- Half field: 38.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.259 | air | stop |
| 2 | 1.51762 | 0.58514 | 1.544 / 55.57 | element 1, asphere |
| 3 | 24.68794 | 0.04131 | air | asphere |
| 4 | 10.85217 | 0.24137 | 1.65 / 21.54 | element 2, asphere |
| 5 | 2.79127 | 0.38567 | air | asphere |
| 6 | 60.63899 | 0.46745 | 1.535 / 56.16 | element 3, asphere |
| 7 | 197.1614 | 0.3829 | air | asphere |
| 8 | -6.69444 | 0.52088 | 1.535 / 56.16 | element 4, asphere |
| 9 | -1.27267 | 0.38625 | air | asphere |
| 10 | -3.11964 | 0.59446 | 1.535 / 56.16 | element 5, asphere |
| 11 | 1.92354 | 0.5 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.33339 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 7.506331E-03 | -4.512954E-02 | 1.006751E-01 | -8.764735E-02 | 0 | 0 | 0 |
| 3 | 0 | -1.394127E-01 | 4.693264E-01 | -6.70328E-01 | 2.820225E-01 | 0 | 0 | 0 |
| 4 | 0 | -1.625579E-01 | 6.236078E-01 | -8.557027E-01 | 3.765263E-01 | 2.557405E-02 | 0 | 0 |
| 5 | -2.14973 | -2.462439E-02 | 2.62773E-01 | -2.428849E-01 | 6.983993E-02 | 7.024283E-02 | 0 | 0 |
| 6 | 0 | -1.129055E-01 | -1.091413E-01 | 3.006164E-01 | -3.330509E-01 | 1.715749E-01 | 0 | 0 |
| 7 | 0 | -7.915829E-02 | -1.165505E-01 | 1.421465E-01 | -1.154202E-01 | 4.978464E-02 | 0 | 0 |
| 8 | 0 | 1.670236E-02 | 9.83899E-02 | -2.770284E-01 | 2.824681E-01 | -1.673378E-01 | 5.173233E-02 | -6.121296E-03 |
| 9 | -5 | -7.644651E-02 | 1.803216E-01 | -1.332146E-01 | 4.865946E-02 | -9.370523E-03 | 9.278256E-04 | -4.546733E-05 |
| 10 | 0 | -4.29493E-02 | 2.119091E-02 | -1.783729E-05 | -1.022848E-03 | 1.745288E-04 | -8.576592E-06 | -1.050195E-07 |
| 11 | -11.78417 | -6.811694E-02 | 2.594775E-02 | -7.49403E-03 | 1.262376E-03 | -1.222612E-04 | 5.279832E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.8 deg | 3.26 | mm | 0.0652 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
