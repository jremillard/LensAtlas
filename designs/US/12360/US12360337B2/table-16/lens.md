# Telephoto lens, 5 elements, 19.89 mm, f/3.53

- lens: US12360337B2/table-16
- source: US12360337B2
- example: Table 16, TABLE-US-00016 in text.md
- type: telephoto lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 19.89
- f_number: 3.53
- half_field_deg: 10.73
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by BEIJING XIAOMI MOBILE SOFTWARE CO., LTD. from the patent "Optical imaging module
and device and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length is
19.89 mm at f/3.53, with a half field of 10.73 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.73 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.703 | 2.69 | 1.544 / 55.9 | element 1, asphere |
| 2 | -18.5851 | 0.1 | air | asphere |
| 3 | -251.7237 | 0.79 | 1.606 / 26.9 | element 2, asphere |
| 4 | 5.6767 | 0.42 | air | asphere |
| 5 | infinity | 0.34 | air | stop in the patent, stop |
| 6 | -118.1425 | 0.81 | 1.544 / 55.9 | element 3, asphere |
| 7 | -6.3415 | 1 | air | asphere |
| 8 | -7.5454 | 1.05 | 1.534 / 55.7 | element 4, asphere |
| 9 | 20.2331 | 0.97 | air | asphere |
| 10 | 6.4192 | 1.86 | 1.667 / 19.2 | element 5, asphere |
| 11 | 7.1202 | 7.86 | air | asphere |
| 12 | infinity | 0.21 | 1.516 / 64.17 |  |
| 13 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.54098 | -6.35039E-04 | -3.027E-05 | -7.04829E-06 | 3.87992E-07 | -5.48491E-08 | 0 |
| 2 | 0 | 1.90422E-03 | -3.54465E-04 | -7.89345E-06 | 4.85644E-06 | -6.26364E-07 | 2.99015E-08 |
| 3 | 0 | -3.30217E-03 | 1.90263E-04 | 1.39628E-05 | -1.1788E-06 | 1.73095E-08 | 0 |
| 4 | -9.17616 | 6.75319E-05 | -5.28383E-04 | 1.53743E-04 | -1.37295E-05 | 1.98346E-07 | 8.27458E-08 |
| 6 | 0 | -3.00946E-03 | -9.1819E-04 | -3.64312E-06 | 6.37312E-06 | -6.48629E-07 | 0 |
| 7 | 0 | -1.37506E-03 | -4.02497E-04 | -5.50299E-05 | 1.20505E-05 | -1.14095E-06 | 0 |
| 8 | 0 | 1.4324E-02 | -1.71188E-03 | 1.1154E-04 | 2.85063E-05 | -8.51407E-06 | 6.85648E-07 |
| 9 | 0 | 1.39351E-02 | -1.25705E-03 | 1.27421E-04 | 4.02824E-06 | -1.63329E-06 | 0 |
| 10 | 0 | -3.51615E-03 | 4.66557E-06 | 2.04815E-05 | 2.89661E-08 | -1.90597E-07 | 0 |
| 11 | 0 | -4.90333E-03 | 1.2245E-04 | -2.499E-06 | 4.14364E-07 | -7.58105E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 19.89 | mm | 0.0796 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
