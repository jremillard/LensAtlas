# Wide-angle lens, 15 elements, 14.2 mm, f/2.9

- lens: US7589905B2/example-1
- source: US7589905B2
- example: Example 1, in text.md
- type: wide-angle lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.2
- f_number: 2.9
- half_field_deg: 57.2
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Canon Kabushiki Kaisha from the patent "Optical system and optical apparatus
including the same". It has 15 elements and 2 aspheric surfaces. The focal length is 14.2 mm at
f/2.9, with a half field of 57.2 degrees.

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
- Half field: 57.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.3471 | 3.5 | 1.80518 / 25.4 | element 1 |
| 2 | 29.3671 | 8.54 | air |  |
| 3 | 51.3387 | 3.5 | 1.58312 / 59.4 | element 2 |
| 4 | 16.0862 | 9.14 | air | asphere |
| 5 | 60.7996 | 6.27 | 1.65411 / 39.7 | element 3 |
| 6 | -157.9678 | 1.24 | air |  |
| 7 | -111.3574 | 2 | 1.60311 / 60.6 | element 4 |
| 8 | 17.1852 | 6.91 | air |  |
| 9 | -80.2956 | 2 | 1.60311 / 60.6 | element 5 |
| 10 | 17.4553 | 7.2 | 1.65411 / 39.7 | element 6 |
| 11 | -130.8727 | 0.15 | air |  |
| 12 | 41.4919 | 3.51 | 1.69894 / 30.1 | element 7 |
| 13 | -427.9398 | 6.44 | air |  |
| 14 | 26.4145 | 2.46 | 1.58267 / 46.4 | element 8 |
| 15 | 9153.9089 | 3.18 | air |  |
| 16 | infinity | 1.34 | air | stop |
| 17 | -72.7688 | 1 | 1.8348 / 42.7 | element 9 |
| 18 | 32.6144 | 0.15 | air |  |
| 19 | 16.2812 | 3.39 | 1.5927 / 35.3 | element 10 |
| 20 | -47.1917 | 0.15 | air |  |
| 21 | 338.4792 | 1 | 1.834 / 37.2 | element 11 |
| 22 | 10.4916 | 5.16 | 1.497 / 81.5 | element 12 |
| 23 | -15.6629 | 1.61 | air |  |
| 24 | -10.489 | 1.2 | 1.834 / 37.2 | element 13 |
| 25 | -88.1324 | 0.15 | air |  |
| 26 | 78.3131 | 7.18 | 1.497 / 81.5 | element 14 |
| 27 | -13.9705 | 0.15 | air |  |
| 28 | -69.8214 | 4.5 | 1.58312 / 59.4 | element 15 |
| 29 | -23.1579 | 40.387038 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.831168 | -5.8768E-06 | -2.09911E-09 | -2.83619E-11 | 1.58639E-14 |
| 29 | 0 | 2.12768E-05 | -1.43503E-08 | 4.82905E-10 | -5.43468E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.2 | mm | 0.0568 | printed | lens table of Example 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 40.3 | mm | 0.161 | printed | lens table of Example 1 in text.md |
| ih | image height of the chief ray, magnitude | 57.2 deg | 21.64 | mm | 0.433 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
