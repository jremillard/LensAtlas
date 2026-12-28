# Wide-angle lens, 4 elements, 0.659 mm, f/2.85

- lens: US9541735B2/example-1
- source: US9541735B2
- example: Example 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.659
- f_number: 2.85
- half_field_deg: 90
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 4 elements and 7
aspheric surfaces. The focal length is 0.659 mm at f/2.85, with a half field of 90 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 90 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.026 | 1.381 | 1.5438 / 55.57 | element 1 |
| 2 | 5.681 | 2.374 | air | asphere |
| 3 | 10.163 | 0.481 | 1.5438 / 55.57 | element 2, asphere |
| 4 | 0.989 | 2.547 | air | asphere |
| 5 | 2.217 | 1.467 | 1.6142 / 25.58 | element 3, asphere |
| 6 | 6.586 | 0.445 | air | asphere |
| 7 | infinity | 0.09 | air | stop |
| 8 | 19.927 | 0.91 | 1.5438 / 55.57 | element 4, asphere |
| 9 | -0.84 | 1.576 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.371 | -1.376E-03 | 3.816E-06 | -6.615E-07 | 7.62E-08 | -3.616E-09 | 0 |
| 3 | 2.844 | 3.348E-03 | -4.216E-04 | 1.448E-05 | -1.493E-07 | -2.682E-09 | 0 |
| 4 | -1.064 | 6.572E-07 | -4.427E-03 | 8.278E-03 | 7.623E-04 | 7.365E-05 | 0 |
| 5 | 1.392 | 1.578E-02 | 1.346E-03 | 1.936E-03 | 2.729E-03 | -5.264E-04 | 0 |
| 6 | 48.45 | 1.314E-01 | 1.502E-01 | 4.177E-01 | -2.076E+00 | 2.321E+00 | -1.07E-09 |
| 8 | -77.3 | -1.851E-01 | -8.097E-01 | -5.157E+00 | -4.587E+00 | 1.592E+02 | -1.104E+01 |
| 9 | -0.8447 | -3.011E-02 | -3.166E-02 | -1.031E-01 | -2.208E-01 | -3.834E-01 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.659 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Image height 1.552 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
