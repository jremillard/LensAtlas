# Camera lens, 13 elements, 35.47 mm, f/1.45

- lens: US9417436B2/example-1
- source: US9417436B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 35.47
- f_number: 1.45
- half_field_deg: 31.38
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus
including the same". It has 13 elements and 2 aspheric surfaces. The focal length is 35.47 mm at
f/1.45, with a half field of 31.38 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.38 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.581 | 3.67 | 1.58313 / 59.4 | element 1 |
| 2 | 25.696 | 13.7 | air | asphere |
| 3 | -102.612 | 1.93 | 1.48749 / 70.2 | element 2 |
| 4 | 46.007 | 2.24 | air |  |
| 5 | 72.682 | 7.07 | 1.91082 / 35.3 | element 3 |
| 6 | -93.316 | 3.65 | air |  |
| 7 | -47.186 | 1.84 | 1.6727 / 32.1 | element 4 |
| 8 | 92.285 | 3.38 | air |  |
| 9 | 95.078 | 4.11 | 1.755 / 52.3 | element 5 |
| 10 | -703.628 | 0.2 | air |  |
| 11 | 79.989 | 8.34 | 1.497 / 81.5 | element 6 |
| 12 | -51.26 | 7.78 | air |  |
| 13 | 46.086 | 5.51 | 1.91082 / 35.3 | element 7 |
| 14 | 3926.015 | 1.51 | air |  |
| 15 | 174.984 | 4.9 | 1.497 / 81.5 | element 8 |
| 16 | -60.342 | 1.56 | 1.65412 / 39.7 | element 9 |
| 17 | 30.716 | 5.98 | air |  |
| 18 | infinity | 6.96 | air | stop |
| 19 | -23.207 | 1.86 | 1.7552 / 27.5 | element 10 |
| 20 | 687.472 | 3.48 | 1.59522 / 67.7 | element 11 |
| 21 | -75.684 | 0.28 | air |  |
| 22 | 83.032 | 7.12 | 1.59522 / 67.7 | element 12 |
| 23 | -36.627 | 0.52 | air |  |
| 24 | -165.342 | 4.42 | 1.854 / 40.4 | element 13, asphere |
| 25 | -43.794 | 39.360242 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | -1.23353E-06 | -5.77048E-09 | 1.2027E-11 | -2.89347E-14 | 1.81064E-17 |
| 24 | 0 | -6.59372E-06 | -5.86159E-10 | -3.77096E-12 | -2.14714E-15 | 6.22348E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35.47 | mm | 0.142 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 39.37 | mm | 0.157 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 31.38 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
