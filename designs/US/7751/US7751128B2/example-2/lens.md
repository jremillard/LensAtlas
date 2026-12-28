# Wide-angle lens, 3 elements, 2.06 mm, f/2.8

- lens: US7751128B2/example-2
- source: US7751128B2
- example: Example 2, TABLE-US-00002 in text.md
- type: wide-angle lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.06
- f_number: 2.8
- half_field_deg: 54.23
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Konica Minolta Opto, Inc. from the patent "Wide-angle lens". It has 3 elements
and 4 aspheric surfaces. The focal length is 2.06 mm at f/2.8, with a half field of 54.23 degrees.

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
- Half field: 54.23 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -57.234 | 0.9 | 1.56384 / 60.31 | element 1 |
| 2 | 2.306 | 2.3 | air |  |
| 3 | 1694.562 | 1.3 | 1.5834 / 30.23 | element 2, asphere |
| 4 | -3 | 1.32 | air | asphere |
| 5 | infinity | 1.06 | air | stop |
| 6 | -24.877 | 1.07 | 1.53048 / 55.72 | element 3, asphere |
| 7 | -1.924 | 1.5 | air | asphere |
| 8 | infinity | 0.3 | 1.5168 / 64.17 |  |
| 9 | infinity | 1.47 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 8.17911479E-03 | 2.4608103235E-03 | -9.69586913443E-04 | 1.87578094609E-04 |
| 4 | 0 | 2.24820452568E-02 | -2.67950619E-03 | 7.66535990629E-05 | 1.14811227355E-04 |
| 6 | 0 | -3.49790657E-03 | -1.19380849927E-02 | 3.31416138898E-02 | -8.63721527112E-03 |
| 7 | 0 | 1.61037276E-02 | 1.17865095923E-02 | -7.3996909961E-03 | 6.41080451032E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.06 | mm | 0.00824 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 54.23 deg | 2.25 | mm | 0.045 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
