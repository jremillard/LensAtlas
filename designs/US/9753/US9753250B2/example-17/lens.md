# Wide-angle lens, 12 elements, 20.5 mm, f/1.45

- lens: US9753250B2/example-17
- source: US9753250B2
- example: Example 17, TABLE-US-00017 in text.md
- type: wide-angle lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20.5
- f_number: 1.45
- half_field_deg: 49.55
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Wide angle lens and image pickup apparatus
using the same". It has 12 elements and 6 aspheric surfaces. The focal length is 20.5 mm at f/1.45,
with a half field of 49.55 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 49.545 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.651 | 2 | 1.48749 / 70.23 | element 1 |
| 2 | 29.547 | 13.23 | air |  |
| 3 | 56.652 | 1.5 | 1.497 / 81.54 | element 2 |
| 4 | 25.457 | 11.44 | air |  |
| 5 | 89.364 | 1.5 | 1.48749 / 70.23 | element 3 |
| 6 | 27.701 | 12.2 | air | asphere |
| 7 | 45.381 | 6.72 | 2.00069 / 25.46 | element 4 |
| 8 | 798.602 | 0.38 | air |  |
| 9 | 33.378 | 1.5 | 1.56732 / 42.82 | element 5 |
| 10 | 22.872 | 12.4 | air |  |
| 11 | -143.899 | 1.5 | 1.85478 / 24.8 | element 6 |
| 12 | 26.755 | 9.14 | 1.72916 / 54.68 | element 7 |
| 13 | -149.601 | 0.4 | air |  |
| 14 | 42.948 | 8.7 | 1.72903 / 54.04 | element 8, asphere |
| 15 | -40.061 | 1 | air | asphere |
| 16 | infinity | 4 | air | stop |
| 17 | 301.783 | 1.5 | 1.58313 / 59.38 | element 9, asphere |
| 18 | 27.28 | 10.32 | air | asphere |
| 19 | 32.922 | 10.25 | 1.497 / 81.54 | element 10 |
| 20 | -39.399 | 0.2 | air |  |
| 21 | 1680.878 | 3.48 | 1.854 / 40.39 | element 11, asphere |
| 22 | -46.112 | 0.37 | air |  |
| 23 | -133.197 | 1.5 | 1.59551 / 39.24 | element 12 |
| 24 | 25.745 | 19.28 | air |  |
| 25 | infinity | 2.5 | 1.51633 / 64.14 |  |
| 26 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | 0 | -1.48852E-06 | -1.48302E-10 | -7.78295E-12 |
| 14 | 0 | -4.38811E-06 | -1.43032E-09 | 2.29471E-12 |
| 15 | 0 | 4.14389E-06 | -3.51908E-09 | 0 |
| 17 | 0 | 7.20975E-06 | -3.28236E-08 | 0 |
| 18 | 0 | 1.04325E-05 | -2.88415E-08 | -3.22816E-11 |
| 21 | 0 | -1.49416E-05 | 2.5764E-09 | -1.64152E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20.5 | mm | 0.082 | printed | TABLE-US-00017 or the text next to it |
| ih | image height of the chief ray, magnitude | 49.545 deg | 21.633 | mm | 0.433 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
