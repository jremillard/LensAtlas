# Camera lens, 17 elements, 24 mm, f/1.4

- lens: US11493730B2/example-5
- source: US11493730B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: camera lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24
- f_number: 1.4
- half_field_deg: 42.03
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and optical apparatus". It
has 17 elements and 2 aspheric surfaces. The focal length is 24 mm at f/1.4, with a half field of
42.03 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.03 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.651 | 2.3 | 1.95375 / 32.3 | element 1 |
| 2 | 28.911 | 5.86 | air |  |
| 3 | 51.892 | 2 | 1.497 / 81.5 | element 2 |
| 4 | 25.028 | 19.73 | air |  |
| 5 | 75.177 | 3.82 | 1.963 / 24.1 | element 3 |
| 6 | -158.59 | 4.99 | air |  |
| 7 | 129.634 | 1.35 | 1.58913 / 61.1 | element 4 |
| 8 | 38.445 | 7.53 | air | asphere |
| 9 | -24.233 | 1.35 | 1.54814 / 45.8 | element 5 |
| 10 | 10583.932 | 5.31 | 1.816 / 46.6 | element 6 |
| 11 | -30.697 | 0.57 | air |  |
| 12 | 280.77 | 1.35 | 1.963 / 24.1 | element 7 |
| 13 | 35.893 | 7.05 | 1.755 / 52.3 | element 8 |
| 14 | -56.869 | 0.5 | air |  |
| 15 | infinity | 8.23 | air | stop |
| 16 | 54.234 | 2.08 | 2.001 / 29.1 | element 9 |
| 17 | 120.611 | 0.1 | air |  |
| 18 | 45.879 | 1.83 | 1.883 / 40.8 | element 10 |
| 19 | 74.468 | 2.16 | air |  |
| 20 | -216.115 | 1.35 | 1.84666 / 23.8 | element 11 |
| 21 | 47.915 | 1.89 | air |  |
| 22 | 64.453 | 3.87 | 1.755 / 52.3 | element 12 |
| 23 | -49.06 | 0.1 | air |  |
| 24 | 1270.29 | 1.35 | 1.84666 / 23.8 | element 13 |
| 25 | 34.484 | 3.55 | air |  |
| 26 | 35.823 | 5.16 | 1.95906 / 17.5 | element 14 |
| 27 | -76.181 | 0.1 | air |  |
| 28 | -138.49 | 1.35 | 1.92286 / 18.9 | element 15 |
| 29 | 31.557 | 0.1 | air |  |
| 30 | 31.557 | 2.99 | 1.43875 / 94.7 | element 16 |
| 31 | 83.354 | 2.92 | air |  |
| 32 | -1220.372 | 1.35 | 1.58913 / 61.1 | element 17, asphere |
| 33 | 5062.602 | 15.79 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | 5.94965E-06 | 5.83946E-09 | -8.69553E-12 |
| 32 | 0 | -2.63191E-05 | -2.5678E-08 | -6.41782E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24 | mm | 0.096 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 42.03 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih` (calculated 21.1948): the printed height is that without distortion.
