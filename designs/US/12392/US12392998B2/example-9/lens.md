# Wide-angle lens, 4 elements, 0.226 mm, f/2.94

- lens: US12392998B2/example-9
- source: US12392998B2
- example: Numerical Example 9, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.226
- f_number: 2.94
- half_field_deg: 59.09
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup
apparatus". It has 4 elements and 4 aspheric surfaces. The focal length is 0.226 mm at f/2.94, with
a half field of 59.09 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 59.09 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1 | 1.5168 / 64.2 |  |
| 2 | infinity | 0.045 | 1.52 / 47 | element 1 |
| 3 | -0.9279 | 0.098 | 1.63 / 24 | element 2, asphere |
| 4 | 0.2679 | 0.063 | air | asphere |
| 5 | infinity | 0.1 | 1.5168 / 64.2 |  |
| 6 | infinity | 0.052 | 1.52 / 47 | element 3, stop |
| 7 | -0.4292 | 0.03 | air | asphere |
| 8 | infinity | 0.1 | 1.5168 / 64.2 |  |
| 9 | infinity | 0.137 | 1.52 / 47 | element 4 |
| 10 | -0.1556 | 0.078 | air | asphere |
| 11 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 12 | infinity | 0.02 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 8.92526 | 3.22132E+02 | -2.77789E+04 | 2.38806E+06 | -1.15657E+08 | 2.23681E+09 |
| 4 | -46.8602 | 2.95948E+02 | -3.70873E+04 | 2.68637E+06 | -9.25452E+07 | 1.17487E+09 |
| 7 | 16.4987 | 9.83713E+00 | 2.85516E+04 | -1.48153E+07 | 3.03313E+09 | -2.24996E+11 |
| 10 | -5.25306 | -8.76883E+01 | 2.41107E+03 | 1.26015E+04 | -2.77019E+06 | 5.18753E+07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.226 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 59.09 deg | 0.28 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: conic constants.
- The conic constants are used as printed (equation (A) has (1+k)); the chief ray at 59.09 deg then
  lands at the printed image height 0.280.
