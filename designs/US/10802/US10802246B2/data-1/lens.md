# Camera lens, 11 elements, 36 mm, f/1.85

- lens: US10802246B2/data-1
- source: US10802246B2
- example: Numerical Data 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36
- f_number: 1.85
- half_field_deg: 31
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus".
It has 11 elements and one aspheric surface. The focal length is 36 mm at f/1.85, with a half field
of 31 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 800 | 1 | 1.8081 / 22.8 | element 1 |
| 2 | 33.296 | 1.92 | air |  |
| 3 | 103.801 | 3.11 | 2.001 / 29.1 | element 2 |
| 4 | -86.901 | 4.09 | air |  |
| 5 | -47.674 | 1.3 | 1.51742 / 52.4 | element 3 |
| 6 | 17.367 | 5.73 | 1.90043 / 37.4 | element 4 |
| 7 | 777.674 | 3.72 | air |  |
| 8 | infinity | 3.62 | air | stop |
| 9 | 64.497 | 2.12 | 1.6968 / 55.5 | element 5 |
| 10 | -262.934 | 3.56 | air |  |
| 11 | -35.963 | 1.3 | 1.58313 / 59.4 | element 6, asphere |
| 12 | -93.55 | 0.13 | air |  |
| 13 | -84.988 | 6.26 | 1.883 / 40.8 | element 7 |
| 14 | -12.701 | 1 | 1.85478 / 24.8 | element 8 |
| 15 | 135 | 5.27 | air |  |
| 16 | 800 | 7.35 | 1.90043 / 37.4 | element 9 |
| 17 | -28.799 | 0.95 | air |  |
| 18 | -109.518 | 2.86 | 1.6968 / 55.5 | element 10 |
| 19 | -53.092 | 11.79 | air |  |
| 20 | -29.766 | 1.7 | 1.5927 / 35.3 | element 11 |
| 21 | -114.3 | 11.669758 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | -4.61997E-05 | -9.22837E-08 | -4.60687E-10 | 1.65555E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36 | mm | 0.144 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 31.0 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 11.66 | mm | 0.0466 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, back
  focus.
- **Doubtful value** `ih` (calculated 21.1449): the printed height is that without distortion.
