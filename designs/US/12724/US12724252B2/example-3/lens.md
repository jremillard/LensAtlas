# Camera lens, 9 elements, 18.4 mm, f/5.71

- lens: US12724252B2/example-3
- source: US12724252B2
- example: Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.4
- f_number: 5.71
- half_field_deg: 19.48
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Zoom optical system, optical apparatus and
method for manufacturing the zoom optical system". It has 9 elements and 5 aspheric surfaces. The
focal length is 18.4 mm at f/5.71, with a half field of 19.48 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 19.477 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 130.766 | 1.2 | 1.727926 / 49.17 | element 1, asphere |
| 2 | 7.203 | 2.864 | air | asphere |
| 3 | 14.601 | 0.9 | 1.49782 / 82.57 | element 2 |
| 4 | 8.389 | 3 | 1.749341 / 42.57 | element 3 |
| 5 | 27.175 | 6.596 | air |  |
| 6 | infinity | 0.7 | air |  |
| 7 | infinity | 0.5 | air | stop |
| 8 | 8.814 | 1.749 | 1.496997 / 81.61 | element 4 |
| 9 | 112.334 | 0.442 | air |  |
| 10 | 10.063 | 1.308 | 1.531131 / 55.75 | element 5 |
| 11 | 10.297 | 0.5 | air |  |
| 12 | 33.074 | 3.477 | 1.496997 / 81.61 | element 6 |
| 13 | -7.477 | 0.9 | 1.619518 / 36.33 | element 7 |
| 14 | -32.358 | 7.308 | air | asphere |
| 15 | -9.518 | 1.2 | 1.882023 / 37.22 | element 8, asphere |
| 16 | -15.063 | 4.787 | air | asphere |
| 17 | 126.42 | 3.455 | 1.90043 / 37.37 | element 9 |
| 18 | -100.736 | 8.643947 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 1 | 1.0197E-06 | -8.9402E-08 | -2.7648E-10 | 3.7893E-12 |
| 2 | 0 | -2.6735E-05 | -6.0936E-07 | 1.625E-09 | -4.0421E-10 |
| 14 | 0 | 3.1906E-04 | 4.8473E-06 | 7.4277E-08 | 3.264E-09 |
| 15 | 0 | 2.4482E-04 | -2.4107E-06 | 1.3351E-09 | -4.9608E-12 |
| 16 | 0.333 | 2.7878E-04 | -1.9504E-06 | 8.178E-09 | -8.9157E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.4 | mm | 0.0736 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 8.647 | mm | 0.0346 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 19.477 deg | 19.477 | mm | 0.39 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `ih`
  (calculated 6.35595). The patent means something else, or the number was misread.
