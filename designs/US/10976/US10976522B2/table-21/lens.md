# Wide-angle lens, 6 elements, 11 mm, f/2.8

- lens: US10976522B2/table-21
- source: US10976522B2
- example: Table 21, TABLE-US-00021 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11
- f_number: 2.8
- half_field_deg: 47.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by HOYA CORPORATION from the patent "Imaging optical system". It has 6 elements
and 8 aspheric surfaces. The focal length is 11 mm at f/2.8, with a half field of 47.5 degrees.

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
| 1 | 6.829 | 7.732 | 1.55332 / 71.7 | element 1, asphere |
| 2 | 6.183 | 1.325 | air | asphere |
| 3 | 64.504 | 2.223 | 1.82115 / 24.1 | element 2, asphere |
| 4 | 14.108 | 5.307 | air | asphere |
| 5 | infinity | 0.18 | air | stop |
| 6 | 5.843 | 1.326 | 1.55332 / 71.7 | element 3, asphere |
| 7 | 30.876 | 0.1 | air | asphere |
| 8 | 12.836 | 1.6 | 1.55032 / 75.5 | element 4 |
| 9 | -13.093 | 0.7 | 1.92119 / 24 | element 5 |
| 10 | 30.572 | 0.1 | air |  |
| 11 | 6.037 | 3.012 | 1.55332 / 71.7 | element 6, asphere |
| 12 | -6.765 | 2.055 | air | asphere |
| 13 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.045 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1 | -6.07307E-04 | -6.73968E-07 | 2.28553E-06 | -1.18627E-06 | 5.1962E-08 | -9.79625E-10 | 7.92505E-12 |
| 2 | -1 | -4.48173E-03 | 1.88495E-03 | -3.12348E-04 | 1.27492E-05 | 1.38634E-06 | -1.1541E-07 | 2.30718E-09 |
| 3 | -1 | 0 | 8.18262E-03 | -1.01357E-03 | 7.75466E-05 | -3.11619E-06 | 4.97278E-08 | 0 |
| 4 | -1 | 0 | 1.014E-02 | -2.0325E-03 | 1.96738E-04 | -9.93824E-06 | 2.04916E-07 | 0 |
| 6 | 0 | 0 | -3.07212E-03 | 8.04937E-03 | -1.20644E-02 | 8.50351E-03 | -2.42048E-03 | 0 |
| 7 | 0 | 0 | 1.65885E-03 | -3.49008E-04 | 1.1675E-03 | -5.18442E-04 | 4.86992E-05 | 0 |
| 11 | 0 | 0 | -1.74966E-03 | -1.58221E-04 | 1.00942E-04 | -8.96702E-06 | 2.37046E-07 | 0 |
| 12 | 0 | 0 | -2.10257E-02 | 5.31297E-03 | -8.43334E-04 | 7.78481E-05 | -2.74338E-06 | 0 |

| surface | A16 | A18 |
|---|---|---|
| 1 | -1.38974E-14 | -8.49025E-17 |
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
| f | focal length |  | 11 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| ih | image height of the chief ray, magnitude | 47.5 deg | 2.784 | mm | 0.0557 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, aspheric terms.
