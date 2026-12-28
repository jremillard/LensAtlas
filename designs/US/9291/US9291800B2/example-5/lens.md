# Wide-angle lens, 6 elements, 2 mm, f/1.44

- lens: US9291800B2/example-5
- source: US9291800B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2
- f_number: 1.44
- half_field_deg: 59.91
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Lens apparatus and image pickup
apparatus including the same". It has 6 elements and 4 aspheric surfaces. The focal length is 2 mm
at f/1.44, with a half field of 59.91 degrees.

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
- Half field: 59.91 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.783 | 0.8 | 1.7725 / 49.6 | element 1 |
| 2 | 5.451 | 2.19 | air |  |
| 3 | 6.519 | 0.8 | 1.55332 / 71.7 | element 2, asphere |
| 4 | 2.139 | 4.69 | air | asphere |
| 5 | 18.835 | 3.22 | 1.95906 / 17.5 | element 3 |
| 6 | -44.018 | 1.89 | air |  |
| 7 | infinity | 0.71 | air | stop |
| 8 | 8.237 | 3.4 | 1.43875 / 94.9 | element 4 |
| 9 | -4.044 | 0.8 | 1.95906 / 17.5 | element 5 |
| 10 | -7.68 | 0.53 | air |  |
| 11 | 9.309 | 3.13 | 1.55332 / 71.7 | element 6, asphere |
| 12 | -4.944 | 3.9 | air | asphere |
| 13 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 14 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -2.13664 | -1.03063E-04 | -1.07352E-04 | 7.73577E-06 | -2.2929E-07 | 2.97657E-09 |
| 4 | -0.960291 | 2.24345E-04 | -3.85137E-04 | 2.07413E-05 | -4.35811E-07 | 2.73398E-08 |
| 11 | -2.31297 | -3.55059E-04 | 2.80314E-05 | 6.45316E-06 | -1.0493E-07 | 1.40978E-09 |
| 12 | -4.62509 | -1.10781E-03 | 1.05266E-04 | 4.66334E-06 | -4.58068E-07 | 4.11357E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 4.73 | mm | 0.0189 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 59.91 deg | 3 | mm | 0.06 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
