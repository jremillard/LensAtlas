# Camera lens, 7 elements, 21.74 mm, f/2.05

- lens: US8854747B2/example-5
- source: US8854747B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 21.74
- f_number: 2.05
- half_field_deg: 32.14
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Optical system and image pickup apparatus
including the same". It has 7 elements and 2 aspheric surfaces. The focal length is 21.74 mm at
f/2.05, with a half field of 32.14 degrees.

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
- Half field: 32.14 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -32.349 | 0.7 | 1.54072 / 47.2 | element 1 |
| 2 | 12.824 | 0.74 | air |  |
| 3 | 14.509 | 3.23 | 1.83481 / 42.7 | element 2 |
| 4 | -61.041 | 2.34 | air |  |
| 5 | infinity | 2.73 | air | stop |
| 6 | 19.039 | 4.51 | 1.883 / 40.8 | element 3 |
| 7 | -9.15 | 0.8 | 1.8 / 29.8 | element 4 |
| 8 | 21.457 | 2.81 | air |  |
| 9 | -8.943 | 0.8 | 1.69895 / 30.1 | element 5 |
| 10 | 392.242 | 0.25 | air |  |
| 11 | 64.175 | 5.64 | 1.883 / 40.8 | element 6 |
| 12 | -15.386 | 0.15 | air |  |
| 13 | 522.487 | 2.31 | 1.6779 / 54.9 | element 7, asphere |
| 14 | -42.132 | 14.44 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 13 | 0 | -6.04522E-05 | -9.02142E-07 | -6.96193E-09 | -2.09444E-12 | -1.97549E-13 |
| 14 | 0 | 2.59992E-05 | -8.76082E-07 | -2.47619E-09 | -7.12892E-12 | 1.25532E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 21.74 | mm | 0.087 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 32.14 deg | 13.66 | mm | 0.273 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
