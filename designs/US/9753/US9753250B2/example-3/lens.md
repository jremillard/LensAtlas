# Wide-angle lens, 11 elements, 22 mm, f/2.03

- lens: US9753250B2/example-3
- source: US9753250B2
- example: Example 3, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 22
- f_number: 2.03
- half_field_deg: 47.53
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Wide angle lens and image pickup apparatus
using the same". It has 11 elements and 5 aspheric surfaces. The focal length is 22 mm at f/2.03,
with a half field of 47.53 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 47.535 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.278 | 1.5 | 1.48749 / 70.23 | element 1 |
| 2 | 13.009 | 11.72 | air |  |
| 3 | 6799.855 | 1.5 | 1.497 / 81.54 | element 2 |
| 4 | 42.755 | 1.09 | air |  |
| 5 | 149.037 | 4.35 | 1.85135 / 40.1 | element 3 |
| 6 | -36.53 | 0.15 | air |  |
| 7 | -73.84 | 1.5 | 1.58313 / 59.38 | element 4, asphere |
| 8 | 49.054 | 3.99 | air | asphere |
| 9 | -55.203 | 1.5 | 1.76182 / 26.52 | element 5 |
| 10 | 49.884 | 4.48 | 1.741 / 52.64 | element 6 |
| 11 | -33.032 | 0.15 | air |  |
| 12 | 81.226 | 5.15 | 1.59282 / 68.63 | element 7 |
| 13 | -22.609 | 1 | air |  |
| 14 | infinity | 4 | air | stop |
| 15 | 57.475 | 1.2 | 1.58313 / 59.38 | element 8, asphere |
| 16 | 21.666 | 7.06 | air | asphere |
| 17 | 56.847 | 5.7 | 1.59282 / 68.63 | element 9 |
| 18 | -25.342 | 0.15 | air |  |
| 19 | 271.005 | 2.09 | 1.8061 / 40.92 | element 10, asphere |
| 20 | -68.583 | 1.5 | 1.68893 / 31.07 | element 11 |
| 21 | 30.211 | 19.72 | air |  |
| 22 | infinity | 2.5 | 1.51633 / 64.14 |  |
| 23 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | 0 | -3.94194E-05 | 6.49186E-08 | -1.59734E-10 |
| 8 | 0 | 1E-05 | 1.36684E-07 | -2.61963E-10 |
| 15 | 0 | 2.02843E-06 | -9.02456E-08 | 0 |
| 16 | 0 | 7.51564E-06 | -8.34159E-08 | 0 |
| 19 | 0 | -1.56339E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 22 | mm | 0.088 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 47.535 deg | 21.633 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
