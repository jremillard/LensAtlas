# Camera lens, 7 elements, 20 mm, f/2.3

- lens: US8854747B2/example-3
- source: US8854747B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20
- f_number: 2.3
- half_field_deg: 34.33
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Optical system and image pickup apparatus
including the same". It has 7 elements and 2 aspheric surfaces. The focal length is 20 mm at f/2.3,
with a half field of 34.33 degrees.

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
- Half field: 34.33 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -33.227 | 0.7 | 1.51742 / 52.4 | element 1 |
| 2 | 12.076 | 1.46 | air |  |
| 3 | 14.691 | 3.95 | 1.83481 / 42.7 | element 2 |
| 4 | -62.386 | 2.95 | air |  |
| 5 | infinity | 1.79 | air | stop |
| 6 | 20.852 | 4.88 | 1.883 / 40.8 | element 3 |
| 7 | -8.162 | 0.8 | 1.7847 / 26.3 | element 4 |
| 8 | 21.452 | 3.02 | air |  |
| 9 | -7.6 | 0.8 | 1.60342 / 38 | element 5 |
| 10 | -129.698 | 0.25 | air |  |
| 11 | 54.254 | 5.34 | 1.883 / 40.8 | element 6 |
| 12 | -16.889 | 0.57 | air |  |
| 13 | -125.979 | 2.46 | 1.58313 / 59.4 | element 7, asphere |
| 14 | -22.664 | 12.49 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 13 | 0 | -8.95334E-05 | -3.30014E-07 | -6.38181E-09 | -7.20222E-14 | -1.49295E-13 |
| 14 | 0 | 4.67959E-05 | -3.01129E-07 | -1.33569E-09 | -9.23216E-12 | 3.68884E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20 | mm | 0.08 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 34.33 deg | 13.66 | mm | 0.273 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, conic
  constants.
