# Camera lens, 6 elements, 14.5 mm, f/2.58

- lens: US8670194B2/embodiment-2
- source: US8670194B2
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.5
- f_number: 2.58
- half_field_deg: 37.21
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Panasonic Corporation from the patent "Single focal length lens system,
interchangeable lens apparatus and camera system". It has 6 elements and 5 aspheric surfaces. The
focal length is 14.5 mm at f/2.58, with a half field of 37.21 degrees.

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
- Half field: 37.2105 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.9571 | 0.5 | 1.48749 / 70.4 | element 1 |
| 2 | 9.1546 | 3.3106 | air |  |
| 3 | 15.4098 | 2.6208 | 1.80825 / 40.9 | element 2, asphere |
| 4 | 68.2699 | 3.981 | air | asphere |
| 5 | infinity | 3.5632 | air | stop |
| 6 | infinity | 1.5746 | air |  |
| 7 | -6.1257 | 0.5 | 1.75211 / 25 | element 3 |
| 8 | 229.167 | 2.7588 | 1.883 / 40.8 | element 4 |
| 9 | -10.1817 | 0.2 | air |  |
| 10 | 32.733 | 4.2114 | 1.66547 / 55.2 | element 5, asphere |
| 11 | -11.6377 | 2.4263 | air | asphere |
| 12 | -286.4565 | 0.9 | 1.684 / 31.3 | element 6, asphere |
| 13 | 53.169 | 15.152092 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | 1.99E-05 | 4.7E-06 | -1.98E-07 | 3.95E-09 | -3.4E-11 | 0 |
| 4 | 0 | -4.01E-05 | 1.06E-05 | -8.67E-07 | 3.37E-08 | -6.64E-10 | 5.11E-12 |
| 10 | 0 | -2.71E-05 | 9.65E-07 | -2.36E-08 | 1.99E-10 | 0 | 0 |
| 11 | 0 | 1.72E-04 | -7.87E-07 | 3.15E-08 | -5.6E-10 | 4.2E-12 | 0 |
| 12 | 0 | 3.96E-05 | -1.24E-06 | 1.41E-08 | -8.76E-11 | 2.33E-13 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.4998 | mm | 0.058 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 15.1521 | mm | 0.0606 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.2105 deg | 10 | mm | 0.2 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
