# Camera lens, 7 elements, 24 mm, f/2

- lens: US8854747B2/example-4
- source: US8854747B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24
- f_number: 2
- half_field_deg: 29.65
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Optical system and image pickup apparatus
including the same". It has 7 elements and 2 aspheric surfaces. The focal length is 24 mm at f/2,
with a half field of 29.65 degrees.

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
- Half field: 29.65 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -36.727 | 0.7 | 1.51742 / 52.4 | element 1 |
| 2 | 13.436 | 0.75 | air |  |
| 3 | 15.011 | 3.47 | 1.83481 / 42.7 | element 2 |
| 4 | -94.93 | 2.78 | air |  |
| 5 | infinity | 2.82 | air | stop |
| 6 | 19.386 | 4.76 | 1.883 / 40.8 | element 3 |
| 7 | -11.085 | 0.8 | 1.80518 / 25.4 | element 4 |
| 8 | 21.32 | 3.52 | air |  |
| 9 | -9.401 | 0.8 | 1.57501 / 41.5 | element 5 |
| 10 | 101.86 | 0.25 | air |  |
| 11 | 45.88 | 5.45 | 1.883 / 40.8 | element 6 |
| 12 | -17.606 | 1.53 | air |  |
| 13 | 452.112 | 3.57 | 1.58313 / 59.4 | element 7, asphere |
| 14 | -60.013 | 12.49 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 13 | 0 | -1.12157E-04 | -8.38411E-07 | -2.87693E-09 | -5.11562E-11 | 2.74733E-13 |
| 14 | 0 | -1.69977E-05 | -6.43681E-07 | -2.41312E-09 | 2.73124E-11 | -4.11866E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24 | mm | 0.096 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 29.65 deg | 13.66 | mm | 0.273 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
