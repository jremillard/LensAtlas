# Wide-angle lens, 7 elements, 5.8 mm, f/1.46

- lens: US10698183B2/table-31
- source: US10698183B2
- example: Table 31, TABLE-US-00031 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.8
- f_number: 1.46
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by HOYA CORPORATION from the patent "Imaging optical system". It has 7 elements
and 6 aspheric surfaces. The focal length is 5.8 mm at f/1.46, with a half field of 60 degrees.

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
| 1 | 7.049 | 2.439 | 1.834 / 37.3 | element 1, asphere |
| 2 | 3.148 | 1.697 | air | asphere |
| 3 | infinity | 0.625 | air | stop |
| 4 | -5.955 | 1 | 1.5168 / 64.2 | element 2 |
| 5 | 277.199 | 3.615 | 2.0509 / 26.9 | element 3 |
| 6 | -11.665 | -0.329 | air |  |
| 7 | infinity | 1.536 | air |  |
| 8 | 11.211 | 5.103 | 1.4971 / 81.6 | element 4, asphere |
| 9 | -7.749 | 0.1 | air | asphere |
| 10 | 22.395 | 0.8 | 1.98613 / 16.5 | element 5 |
| 11 | 8.832 | 5.278 | 1.4971 / 81.6 | element 6 |
| 12 | -13.696 | 1.135 | air |  |
| 13 | 11.633 | 2.5 | 1.8061 / 40.7 | element 7, asphere |
| 14 | 13.861 | 3.555 | air | asphere |
| 15 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 16 | infinity | 0.045 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -5 | -7.45235E-06 | -8.8653E-05 | 4.60034E-06 | -8.69499E-08 | 4.66106E-10 |
| 2 | -1 | -2.00355E-03 | 2.76447E-05 | -1.6857E-05 | 5.5963E-06 | -3.42047E-07 |
| 8 | 0 | -4.80544E-04 | 1.18067E-05 | -4.04222E-07 | 1.26446E-08 | -1.25242E-10 |
| 9 | 0 | 3.90951E-04 | 6.28772E-06 | -9.41114E-08 | 1.22979E-09 | 7.97578E-11 |
| 13 | 0 | -4.5096E-04 | 1.33152E-05 | -4.55111E-07 | 4.11886E-10 | 8.04234E-11 |
| 14 | 0 | -1.80547E-03 | 5.19193E-05 | -1.86995E-06 | 3.72041E-08 | -2.81109E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.8 | mm | 0.051 | printed | TABLE-US-00031 or the text next to it |
| ih | image height of the chief ray, magnitude | 60 deg | 4.032 | mm | 0.0806 | printed | TABLE-US-00031 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
