# Wide-angle lens, 6 elements, 9 mm, f/2.8

- lens: US10976522B2/table-1
- source: US10976522B2
- example: Table 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9
- f_number: 2.8
- half_field_deg: 47.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by HOYA CORPORATION from the patent "Imaging optical system". It has 6 elements
and 8 aspheric surfaces. The focal length is 9 mm at f/2.8, with a half field of 47.5 degrees.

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
| 1 | 6.017 | 6.352 | 1.55332 / 71.7 | element 1, asphere |
| 2 | 4.095 | 2.443 | air | asphere |
| 3 | 42.909 | 2.404 | 1.82115 / 24.1 | element 2, asphere |
| 4 | 14.557 | 3.942 | air | asphere |
| 5 | infinity | 0.249 | air | stop |
| 6 | 5.929 | 1.933 | 1.55332 / 71.7 | element 3, asphere |
| 7 | -7.857 | 0.1 | air | asphere |
| 8 | 21.132 | 1.617 | 1.55032 / 75.5 | element 4 |
| 9 | -21.132 | 0.7 | 1.80809 / 22.8 | element 5 |
| 10 | 11.655 | 0.198 | air |  |
| 11 | 8.911 | 2.561 | 1.55332 / 71.7 | element 6, asphere |
| 12 | -7.592 | 2.055 | air | asphere |
| 13 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.045 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1 | 1.936E-04 | -6.81542E-05 | 5.13027E-06 | -1.478E-06 | 5.92027E-08 | -1.1238E-09 | 8.53266E-12 |
| 2 | -1 | 6.09363E-04 | -9.79823E-04 | -6.34016E-05 | -1.86492E-06 | 3.90749E-06 | -3.57191E-07 | 9.14E-09 |
| 3 | -1 | 0 | 3.83492E-03 | -2.14977E-04 | 2.79634E-05 | -2.90421E-06 | 9.53234E-08 | 0 |
| 4 | -1 | 0 | 4.39856E-03 | -3.47793E-04 | -2.93019E-05 | 4.19167E-06 | -1.1539E-07 | 0 |
| 6 | 0 | 0 | -8.4532E-04 | 1.24536E-04 | -3.08837E-04 | 1.07146E-04 | 0 | 0 |
| 7 | 0 | 0 | 2.79929E-03 | 3.5816E-04 | -2.00831E-04 | 2.68127E-05 | 0 | 0 |
| 11 | 0 | 0 | 1.23207E-03 | 3.48541E-04 | -1.14214E-04 | 1.1331E-05 | -4.14528E-07 | 0 |
| 12 | 0 | 0 | -1.44702E-02 | 3.25047E-03 | -3.76196E-04 | 2.23555E-05 | -5.47296E-07 | 0 |

| surface | A16 | A18 |
|---|---|---|
| 1 | 1.23881E-14 | -3.3893E-16 |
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
| f | focal length |  | 9 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 47.5 deg | 2.784 | mm | 0.0557 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, aspheric terms.
