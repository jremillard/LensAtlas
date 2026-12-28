# Wide-angle lens, 6 elements, 9.5 mm, f/2.8

- lens: US10976522B2/table-6
- source: US10976522B2
- example: Table 6, TABLE-US-00006 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.5
- f_number: 2.8
- half_field_deg: 47.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by HOYA CORPORATION from the patent "Imaging optical system". It has 6 elements
and 8 aspheric surfaces. The focal length is 9.5 mm at f/2.8, with a half field of 47.5 degrees.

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
- Half field: 47.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.254 | 6.554 | 1.55332 / 71.7 | element 1, asphere |
| 2 | 4.576 | 1.62 | air | asphere |
| 3 | 30.772 | 1.995 | 1.82115 / 24.1 | element 2, asphere |
| 4 | 13.328 | 4.929 | air | asphere |
| 5 | infinity | 0.218 | air | stop |
| 6 | 5.578 | 1.862 | 1.55332 / 71.7 | element 3, asphere |
| 7 | -12.347 | 0.1 | air | asphere |
| 8 | 24.394 | 1.578 | 1.55032 / 75.5 | element 4 |
| 9 | -24.394 | 0.7 | 1.80518 / 25.5 | element 5 |
| 10 | 9.091 | 0.1 | air |  |
| 11 | 6.143 | 2.843 | 1.55332 / 71.7 | element 6, asphere |
| 12 | -7.065 | 2.055 | air | asphere |
| 13 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.045 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1 | 1.19311E-04 | -9.26126E-05 | 1.133E-06 | -1.26591E-06 | 5.48933E-08 | -1.11127E-09 | 8.96002E-12 |
| 2 | -1 | 3.66659E-04 | -2.562E-04 | -1.40492E-04 | -1.46788E-06 | 3.3704E-06 | -2.86379E-07 | 7.05873E-09 |
| 3 | -1 | 0 | 5.57175E-03 | -7.21704E-04 | 7.07813E-05 | -3.96059E-06 | 8.81697E-08 | 0 |
| 4 | -1 | 0 | 5.7573E-03 | -1.2175E-03 | 1.28033E-04 | -7.58125E-06 | 1.92122E-07 | 0 |
| 6 | 0 | 0 | -5.82839E-04 | -8.963E-04 | 7.20495E-04 | -2.60024E-04 | 0 | 0 |
| 7 | 0 | 0 | 1.59966E-03 | 5.9305E-04 | -7.91491E-05 | -2.12089E-05 | 0 | 0 |
| 11 | 0 | 0 | -1.76491E-03 | 2.58565E-04 | -2.52931E-05 | 3.68661E-06 | -2.82535E-07 | 0 |
| 12 | 0 | 0 | -1.87823E-02 | 4.18767E-03 | -6.00738E-04 | 5.23804E-05 | -1.87315E-06 | 0 |

| surface | A16 | A18 |
|---|---|---|
| 1 | 1.40249E-14 | -4.01686E-16 |
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 11 | 0 | 0 |
| 12 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.5 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 47.5 deg | 2.784 | mm | 0.0557 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, aspheric terms.
