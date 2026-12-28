# Camera lens, 6 elements, 13 mm, f/2.88

- lens: US12372752B2/example-1
- source: US12372752B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 13
- f_number: 2.88
- half_field_deg: 31.25
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus
having the same". It has 6 elements and 6 aspheric surfaces. The focal length is 13 mm at f/2.88,
with a half field of 31.25 degrees.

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
- Half field: 31.25 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.172 | 0.75 | 1.788 / 47.4 | element 1 |
| 2 | 12.606 | 0.86 | air |  |
| 3 | infinity | 0.42 | air | stop |
| 4 | 6.266 | 0.9 | 1.883 / 40.8 | element 2 |
| 5 | -115.141 | 0.4 | 1.72825 / 28.5 | element 3 |
| 6 | 4.413 | 1.89 | air |  |
| 7 | -11.615 | 0.8 | 1.6707 / 19.3 | element 4, asphere |
| 8 | -68.826 | 0.46 | air | asphere |
| 9 | -6.873 | 1.25 | 1.6155 / 25.8 | element 5, asphere |
| 10 | -4.882 | 0.61 | air | asphere |
| 11 | 7.239 | 1.9 | 1.535 / 56 | element 6, asphere |
| 12 | 8.458 | 5.108663 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 7 | 0 | -1.17343E-02 | 6.62086E-04 | 7.11821E-05 | -1.57795E-05 | 1.24628E-07 | 0 |
| 8 | 0 | -9.33591E-03 | 9.1048E-04 | -5.56359E-05 | 1.86493E-06 | -2.51762E-08 | 0 |
| 9 | 0 | 8.82669E-03 | -7.18264E-04 | 3.71234E-05 | -8.01992E-07 | 8.77474E-10 | 0 |
| 10 | 0 | 3.9216E-03 | 9.31874E-05 | -8.10394E-06 | 2.9102E-07 | -2.38551E-09 | 0 |
| 11 | 0 | -7.49451E-03 | 3.07261E-04 | -5.64465E-06 | 9.78774E-10 | 1.44863E-09 | -1.61988E-11 |
| 12 | 0 | -6.85204E-03 | 2.8222E-04 | -1.01045E-05 | 2.47381E-07 | -3.2854E-09 | 1.78261E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 13 | mm | 0.052 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 14.598 | mm | 0.117 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 6.753 | mm | 0.054 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.828 | mm | 0.0466 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 5.111 | mm | 0.0204 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 31.25 deg | 7.89 | mm | 0.158 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
