# Camera lens, 6 elements, 12.61 mm, f/2.88

- lens: US12372752B2/example-2
- source: US12372752B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.61
- f_number: 2.88
- half_field_deg: 32.03
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus
having the same". It has 6 elements and 6 aspheric surfaces. The focal length is 12.61 mm at f/2.88,
with a half field of 32.03 degrees.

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
- Half field: 32.03 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.823 | 1.15 | 1.883 / 40.8 | element 1 |
| 2 | 16.892 | 2.16 | air |  |
| 3 | infinity | 0.52 | air | stop |
| 4 | 6.147 | 0.91 | 2.001 / 29.1 | element 2 |
| 5 | -25.011 | 0.1 | air |  |
| 6 | -14.102 | 0.4 | 1.92286 / 20.9 | element 3 |
| 7 | 5.154 | 1.5 | air |  |
| 8 | -45.358 | 0.8 | 1.6707 / 19.3 | element 4, asphere |
| 9 | -357.393 | 0.57 | air | asphere |
| 10 | -255.281 | 1.25 | 1.6391 / 23.5 | element 5, asphere |
| 11 | -11.726 | 0.15 | air | asphere |
| 12 | 6.2 | 1.9 | 1.5439 / 56 | element 6, asphere |
| 13 | 6.564 | 4.817244 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 8 | 0 | -4.2682E-03 | 1.7777E-03 | -2.26805E-04 | 1.4259E-05 | -3.72229E-07 | 0 |
| 9 | 0 | -1.10581E-02 | 2.37005E-03 | -2.13564E-04 | 9.92956E-06 | -1.98013E-07 | 0 |
| 10 | 0 | -2.65169E-03 | 3.87732E-04 | -3.29307E-05 | 1.5118E-06 | -2.70444E-08 | 0 |
| 11 | 0 | 1.51347E-03 | -3.58082E-04 | 3.04816E-05 | -1.03923E-06 | 1.28063E-08 | 0 |
| 12 | 0 | -7.34033E-03 | 2.53991E-05 | 1.97107E-05 | -1.02262E-06 | 2.13649E-08 | -1.76667E-10 |
| 13 | 0 | -6.88663E-03 | 1.95188E-04 | -4.24138E-06 | 3.40242E-08 | 7.1716E-10 | -1.74573E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.61 | mm | 0.0504 | printed | TABLE-US-00002 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 19.607 | mm | 0.157 | printed | TABLE-US-00002 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.002 | mm | 0.04 | printed | TABLE-US-00002 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.05 | mm | 0.0324 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 4.815 | mm | 0.0193 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 32.03 deg | 7.89 | mm | 0.158 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
