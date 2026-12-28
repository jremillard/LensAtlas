# Camera lens, 7 elements, 21.78 mm, f/2.05

- lens: US8854747B2/example-1
- source: US8854747B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 21.78
- f_number: 2.05
- half_field_deg: 32.09
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Optical system and image pickup apparatus
including the same". It has 7 elements and 2 aspheric surfaces. The focal length is 21.78 mm at
f/2.05, with a half field of 32.09 degrees.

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
- Half field: 32.09 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -30.023 | 0.7 | 1.51742 / 52.4 | element 1 |
| 2 | 12.543 | 0.93 | air |  |
| 3 | 14.331 | 3.26 | 1.83481 / 42.7 | element 2 |
| 4 | -61.934 | 1.94 | air |  |
| 5 | infinity | 3.14 | air | stop |
| 6 | 19.402 | 3.98 | 1.883 / 40.8 | element 3 |
| 7 | -10.941 | 0.8 | 1.78472 / 25.7 | element 4 |
| 8 | 19.741 | 3.26 | air |  |
| 9 | -8.483 | 0.8 | 1.62588 / 35.7 | element 5 |
| 10 | -247.157 | 0.25 | air |  |
| 11 | 59.414 | 5.6 | 1.883 / 40.8 | element 6 |
| 12 | -15.716 | 0.15 | air |  |
| 13 | -65.386 | 2.32 | 1.58313 / 59.4 | element 7, asphere |
| 14 | -26.414 | 14.2 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 13 | 0 | -1.06417E-04 | -2.68284E-07 | -5.69512E-09 | -5.83577E-14 | -4.69051E-14 |
| 14 | 0 | 6.63637E-06 | -1.81488E-07 | -8.38345E-10 | -2.73326E-12 | 3.03992E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 21.78 | mm | 0.0871 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 32.09 deg | 13.66 | mm | 0.273 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, conic
  constants.
