# Camera lens, 7 elements, 21 mm, f/1.76

- lens: US8400719B2/example-6
- source: US8400719B2
- example: Numerical Example 6, TABLE-US-00006 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 21
- f_number: 1.76
- half_field_deg: 27.67
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Panasonic Corporation from the patent "Lens system, interchangeable lens apparatus,
and camera system". It has 7 elements and 2 aspheric surfaces. The focal length is 21 mm at f/1.76,
with a half field of 27.67 degrees.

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
- Half field: 27.6727 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.9437 | 2.3791 | 1.95 / 45 | element 1 |
| 2 | 47.7283 | 0.2 | air |  |
| 3 | 15.4191 | 2.2492 | 1.68893 / 31.1 | element 2 |
| 4 | 11.3321 | 4.7357 | air | asphere |
| 5 | infinity | 3.9088 | air | stop |
| 6 | -9.2215 | 0.7 | 1.6 / 30 | element 3 |
| 7 | 20.3804 | 0.01 | 1.56732 / 42.8 | element 4 |
| 8 | 20.3804 | 4.4405 | 1.85808 / 47.3 | element 5 |
| 9 | -10.0129 | 0.2 | air |  |
| 10 | -9.3405 | 0.7 | 1.62004 / 36.3 | element 6 |
| 11 | -1662.6866 | 0.4603 | air | asphere |
| 12 | 63.7538 | 3.5174 | 1.95 / 45 | element 7 |
| 13 | -17.4577 | 16.502093 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | 7.83179E-07 | -4.3896E-07 | 0 |
| 11 | 0 | 1.07095E-04 | -6.69901E-08 | -2.26973E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20.9999 | mm | 0.084 | printed | TABLE-US-00006 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 16.50214 | mm | 0.066 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 27.6727 deg | 10.6 | mm | 0.212 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
