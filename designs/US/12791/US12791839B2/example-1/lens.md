# Wide-angle lens, 5 elements, 21.4 mm, f/5.6

- lens: US12791839B2/example-1
- source: US12791839B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 21.4
- f_number: 5.6
- half_field_deg: 45.37
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Optical system and apparatus including
optical system". It has 5 elements and 2 aspheric surfaces. The focal length is 21.4 mm at f/5.6,
with a half field of 45.37 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45.367 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.738 | 0.75 | 1.881 / 40.1 | element 1 |
| 2 | 9.062 | 1.16 | air |  |
| 3 | infinity | 1.01 | air | stop |
| 4 | -7.257 | 0.4 | 1.80809 / 22.8 | element 2 |
| 5 | -21.613 | 0.1 | air |  |
| 6 | 150.19 | 2.39 | 1.7725 / 49.6 | element 3 |
| 7 | -10.27 | 0.4 | air |  |
| 8 | 49.181 | 1.61 | 1.881 / 40.1 | element 4 |
| 9 | -38.91 | 4.69 | air |  |
| 10 | -9.168 | 1.3 | 1.535 / 55.7 | element 5, asphere |
| 11 | -31.991 | 12 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | -4.41101E-04 | -1.45607E-06 | 6.00534E-08 |
| 11 | 0 | -1.19673E-04 | 3.67228E-06 | -1.93542E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 21.4 | mm | 0.0856 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 12 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 45.367 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
