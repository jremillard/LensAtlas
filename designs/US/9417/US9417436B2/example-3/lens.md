# Camera lens, 14 elements, 35.22 mm, f/1.45

- lens: US9417436B2/example-3
- source: US9417436B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 35.22
- f_number: 1.45
- half_field_deg: 31.56
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus
including the same". It has 14 elements and 2 aspheric surfaces. The focal length is 35.22 mm at
f/1.45, with a half field of 31.56 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.56 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.151 | 3.67 | 1.58313 / 59.4 | element 1 |
| 2 | 26.609 | 11.23 | air | asphere |
| 3 | infinity | 1.93 | 1.48749 / 70.2 | element 2 |
| 4 | 47.766 | 4.41 | air |  |
| 5 | 426.728 | 3.71 | 1.91082 / 35.3 | element 3 |
| 6 | -139.476 | 5.84 | air |  |
| 7 | -39.277 | 1.84 | 1.59551 / 39.2 | element 4 |
| 8 | 305.406 | 2.09 | air |  |
| 9 | 84.082 | 7.09 | 1.883 / 40.8 | element 5 |
| 10 | -80.281 | 0.2 | air |  |
| 11 | 620.405 | 7.2 | 1.497 / 81.5 | element 6 |
| 12 | -40.008 | 1.2 | 1.7552 / 27.5 | element 7 |
| 13 | -66.912 | 7.63 | air |  |
| 14 | 44.776 | 5.91 | 1.91082 / 35.3 | element 8 |
| 15 | -1578.636 | 0.97 | air |  |
| 16 | 183.879 | 5.12 | 1.497 / 81.5 | element 9 |
| 17 | -53.836 | 1.56 | 1.65412 / 39.7 | element 10 |
| 18 | 29.931 | 5.99 | air |  |
| 19 | infinity | 6.96 | air | stop |
| 20 | -22.265 | 1.86 | 1.7552 / 27.5 | element 11 |
| 21 | -2294.463 | 3.56 | 1.59522 / 67.7 | element 12 |
| 22 | -63.002 | 0.23 | air |  |
| 23 | 89.422 | 7.14 | 1.59522 / 67.7 | element 13 |
| 24 | -34.732 | 0.3 | air |  |
| 25 | -141.12 | 4.33 | 1.854 / 40.4 | element 14, asphere |
| 26 | -44.005 | 39.019573 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | -6.70614E-07 | -3.58847E-09 | 6.59574E-12 | -1.46451E-14 | 8.71825E-18 |
| 25 | 0 | -6.60341E-06 | -7.419E-10 | -4.55318E-12 | 2.18534E-15 | -1.01563E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35.22 | mm | 0.141 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 39 | mm | 0.156 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 31.56 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
