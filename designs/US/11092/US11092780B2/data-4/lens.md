# Camera lens, 15 elements, 83 mm, f/1.24

- lens: US11092780B2/data-4
- source: US11092780B2
- example: Numerical Data 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 83
- f_number: 1.24
- half_field_deg: 14.61
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Image pickup optical system and image
pickup apparatus including the same". It has 15 elements and one aspheric surface. The focal length
is 83 mm at f/1.24, with a half field of 14.61 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.61 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 85.893 | 5.13 | 1.90043 / 37.4 | element 1 |
| 2 | 152.532 | 0.4 | air |  |
| 3 | 105.018 | 10.32 | 1.43875 / 94.7 | element 2 |
| 4 | -436.487 | 2.8 | 1.65412 / 39.7 | element 3 |
| 5 | 83.234 | 15.17 | air |  |
| 6 | 49.831 | 9.34 | 1.59522 / 67.7 | element 4 |
| 7 | 192.004 | 0.4 | air |  |
| 8 | 42.117 | 9.43 | 1.59522 / 67.7 | element 5 |
| 9 | 136.933 | 5.71 | air |  |
| 10 | 81.733 | 2 | 1.72047 / 34.7 | element 6, asphere |
| 11 | 26.954 | 10.32 | air |  |
| 12 | infinity | 5.33 | air | stop |
| 13 | -53.697 | 1.49 | 1.6727 / 32.1 | element 7 |
| 14 | 69.268 | 1 | 1.53876 / 44.7 | element 8 |
| 15 | 116.26 | 7.44 | 1.883 / 40.8 | element 9 |
| 16 | -42.531 | 1.5 | air |  |
| 17 | -39.099 | 1.58 | 1.61293 / 37 | element 10 |
| 18 | 50.782 | 7.03 | 1.91082 / 35.3 | element 11 |
| 19 | -116.755 | 1.5 | air |  |
| 20 | 156.232 | 8.34 | 1.883 / 40.8 | element 12 |
| 21 | -45.295 | 1.67 | 1.64769 / 33.8 | element 13 |
| 22 | 132.087 | 4.93 | air |  |
| 23 | -57.767 | 1.8 | 1.59551 / 39.2 | element 14 |
| 24 | 412.298 | 0.5 | air |  |
| 25 | 102.816 | 3.82 | 1.90043 / 37.4 | element 15 |
| 26 | -748.949 | 11.73 | air |  |
| 27 | infinity | 2.3 | 1.51633 / 64.1 |  |
| 28 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | -2.21529E-06 | -6.51574E-11 | 1.97966E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 83 | mm | 0.332 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 14.25 | mm | 0.057 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 14.61 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
