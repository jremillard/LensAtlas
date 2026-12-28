# Camera lens, 11 elements, 34.528 mm, f/1.85

- lens: US10802246B2/data-2
- source: US10802246B2
- example: Numerical Data 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 34.528
- f_number: 1.85
- half_field_deg: 32.07
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus".
It has 11 elements and one aspheric surface. The focal length is 34.528 mm at f/1.85, with a half
field of 32.07 degrees.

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
- Half field: 32.07 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -900.253 | 1 | 1.8081 / 22.8 | element 1 |
| 2 | 32.961 | 2.61 | air |  |
| 3 | 128.53 | 2.84 | 2.00069 / 25.5 | element 2 |
| 4 | -85.228 | 6.2 | air |  |
| 5 | -55.357 | 1.3 | 1.51742 / 52.4 | element 3 |
| 6 | 18.269 | 5.79 | 1.90043 / 37.4 | element 4 |
| 7 | -463.005 | 4.28 | air |  |
| 8 | infinity | 3.03 | air | stop |
| 9 | 59.088 | 2.09 | 1.6968 / 55.5 | element 5 |
| 10 | -900.142 | 3.73 | air |  |
| 11 | -37.39 | 1.3 | 1.58313 / 59.4 | element 6, asphere |
| 12 | -57.954 | 0.47 | air |  |
| 13 | -99.383 | 5.42 | 1.883 / 40.8 | element 7 |
| 14 | -12.804 | 1 | 1.85478 / 24.8 | element 8 |
| 15 | 76.703 | 6.93 | air |  |
| 16 | 485.755 | 7.4 | 1.90043 / 37.4 | element 9 |
| 17 | -30.773 | 0.95 | air |  |
| 18 | -456.823 | 3.38 | 1.7725 / 49.6 | element 10 |
| 19 | -63.996 | 9.76 | air |  |
| 20 | -31.886 | 1.7 | 1.64769 / 33.8 | element 11 |
| 21 | -352.044 | 12.005101 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | -4.0593E-05 | -8.25628E-08 | -1.52011E-10 | -1.03595E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 34.528 | mm | 0.138 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 32.07 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 12 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, back
  focus.
