# Camera lens, 10 elements, 51.5 mm, f/1.85

- lens: US12386162B2/example-24
- source: US12386162B2
- example: Example 24, TABLE-US-00024 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.5
- f_number: 1.85
- half_field_deg: 22.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Optical system, optical apparatus, and method of
manufacturing optical system". It has 10 elements and 3 aspheric surfaces. The focal length is 51.5
mm at f/1.85, with a half field of 22.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -47.29734 | 2 | 1.6727 / 32.2 | element 1 |
| 2 | 2331.0662 | 3.67 | air |  |
| 3 | -71.21945 | 4 | 1.72916 / 54.6 | element 2 |
| 4 | -42.49265 | 0.1 | air |  |
| 5 | 34.70954 | 6 | 1.804 / 46.6 | element 3, asphere |
| 6 | 6260.9029 | 0.947 | air |  |
| 7 | 27.53256 | 5 | 1.59319 / 67.9 | element 4 |
| 8 | 40.45186 | 1.5 | 1.64769 / 33.7 | element 5 |
| 9 | 19.4803 | 5.755 | air |  |
| 10 | infinity | 14.069 | air | stop |
| 11 | -21.95759 | 2.5 | 1.497 / 81.6 | element 6 |
| 12 | -17.9799 | 0.5 | air |  |
| 13 | -17.33726 | 1.1 | 1.6727 / 32.2 | element 7 |
| 14 | -65.42718 | 0.387 | air |  |
| 15 | 210.98797 | 6 | 1.75501 / 51.2 | element 8, asphere |
| 16 | -24.41048 | 6.646 | air | asphere |
| 17 | 79.42309 | 2.5 | 1.94595 / 18 | element 9 |
| 18 | 102.63179 | 8.767 | air |  |
| 19 | -46.77211 | 1.9 | 1.84666 / 23.8 | element 10 |
| 20 | -182.21442 | 7 | air |  |
| 21 | infinity | 1.6 | 1.5168 / 63.9 |  |
| 22 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -1.79931E-06 | -1.35228E-09 | 1.30531E-12 | -3.27717E-15 |
| 15 | 0 | -1.14256E-06 | -1.3037E-08 | 1.13854E-10 | -1.79669E-13 |
| 16 | 0 | 6.47116E-06 | 6.32503E-09 | -2.44521E-11 | 2.46075E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.5 | mm | 0.206 | printed | TABLE-US-00024 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 9.6 | mm | 0.051 | printed | TABLE-US-00024 or the text next to it |
| ih | image height of the chief ray, magnitude | 22.9 deg | 21.7 | mm | 0.434 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
