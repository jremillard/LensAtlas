# Wide-angle lens, 7 elements, 4.935 mm, f/1.46

- lens: US10698183B2/table-36
- source: US10698183B2
- example: Table 36, TABLE-US-00036 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.935
- f_number: 1.46
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by HOYA CORPORATION from the patent "Imaging optical system". It has 7 elements
and 6 aspheric surfaces. The focal length is 4.935 mm at f/1.46, with a half field of 60 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 60 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.4 | 1.36 | 1.77377 / 47.2 | element 1, asphere |
| 2 | 3.662 | 3.32 | air | asphere |
| 3 | infinity | 0.66 | air | stop |
| 4 | -7.18 | 0.82 | 1.51742 / 52.2 | element 2 |
| 5 | 32.3 | 6.51 | 2.001 / 29.1 | element 3 |
| 6 | -14.15 | -0.43 | air |  |
| 7 | infinity | 0.63 | air |  |
| 8 | 10.35 | 5 | 1.4971 / 81.6 | element 4, asphere |
| 9 | -11.02 | 0.79 | air | asphere |
| 10 | 42.8 | 0.8 | 1.94595 / 18 | element 5 |
| 11 | 9.3 | 4.56 | 1.55032 / 75.5 | element 6 |
| 12 | -14.27 | 2.25 | air |  |
| 13 | 17.37 | 2.93 | 1.83441 / 37.3 | element 7, asphere |
| 14 | 25.21 | 3.353 | air | asphere |
| 15 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 16 | infinity | 0.045 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -8 | -2.2569E-03 | 1.0703E-04 | -3.0437E-06 | 5.474E-08 | -4.7288E-10 |
| 2 | -1 | -3.1064E-03 | 2.4371E-04 | -8.5584E-06 | 2.8519E-07 | 5.7141E-09 |
| 8 | 0 | -2.1874E-04 | 3.6765E-06 | -9.604E-08 | 3.249E-09 | -1.4551E-11 |
| 9 | 0 | 4.3019E-04 | -8.4337E-07 | 8.6037E-08 | -2.6323E-09 | 8.5694E-11 |
| 13 | 0 | 7.2584E-05 | -7.2405E-06 | 6.2897E-08 | -6.0759E-09 | 1.7485E-10 |
| 14 | 0 | -1.4975E-04 | -1.0876E-05 | -1.9659E-07 | 6.2407E-09 | 1.1804E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.935 | mm | 0.0197 | printed | TABLE-US-00036 or the text next to it |
| ih | image height of the chief ray, magnitude | 60 deg | 4.032 | mm | 0.0806 | printed | TABLE-US-00036 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
