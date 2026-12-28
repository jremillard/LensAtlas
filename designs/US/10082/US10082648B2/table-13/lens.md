# Wide-angle lens, 7 elements, 6.26 mm, f/1.6

- lens: US10082648B2/table-13
- source: US10082648B2
- example: Table 13, TABLE-US-00013 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.26
- f_number: 1.6
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by HOYA CORPORATION from the patent "Imaging optical system". It has 7 elements
and 4 aspheric surfaces. The focal length is 6.26 mm at f/1.6, with a half field of 50 degrees.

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
- Half field: 50 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.838 | 4.07 | 1.58313 / 59.5 | element 1, asphere |
| 2 | 2.767 | 3.553 | air | asphere |
| 3 | -9.748 | 2.36 | 1.8208 / 42.7 | element 2, asphere |
| 4 | -7.041 | 0.452 | air | asphere |
| 5 | infinity | 3.519 | air | stop |
| 6 | -21.951 | 1.424 | 1.55032 / 75.5 | element 3 |
| 7 | -8.208 | 2.096 | air |  |
| 8 | 10.873 | 3.676 | 1.55032 / 75.5 | element 4 |
| 9 | -32.839 | 0.05 | air |  |
| 10 | -56.671 | 1 | 1.84666 / 23.8 | element 5 |
| 11 | 8.367 | 3.259 | 1.7725 / 49.6 | element 6 |
| 12 | 124.293 | 0.1 | air |  |
| 13 | 7.775 | 2.43 | 1.7725 / 49.6 | element 7 |
| 14 | 15.057 | 3 | air |  |
| 15 | infinity | 1.9 | 1.5168 / 64.2 |  |
| 16 | infinity | 0.045 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1 | -6.89798E-04 | -2.32004E-05 | 6.59414E-07 | -4.66118E-09 |
| 2 | -1 | -4.96111E-04 | -1.16038E-04 | 6.549E-06 | -4.9158E-08 |
| 3 | -1 | -1.45785E-03 | -8.37288E-05 | 4.66001E-08 | -3.99011E-07 |
| 4 | -1 | -9.21826E-04 | -2.13943E-05 | -1.49741E-06 | 2.91835E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.26 | mm | 0.025 | printed | TABLE-US-00013 or the text next to it |
| ih | image height of the chief ray, magnitude | 50 deg | 3.82 | mm | 0.0764 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
