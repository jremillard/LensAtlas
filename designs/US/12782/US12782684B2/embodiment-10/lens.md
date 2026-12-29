# Telephoto lens, 4 elements, 22.363 mm, f/4.04

- lens: US12782684B2/embodiment-10
- source: US12782684B2
- example: Embodiment 10, TABLE-US-00019 in text.md
- type: telephoto lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 22.363
- f_number: 4.04
- half_field_deg: 9.02
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 4 elements and 6 aspheric surfaces. The focal length is 22.363 mm at f/4.04, with a half field
of 9.02 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.015 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 4.489 | 2.298 | 1.497 / 81.6 | element 1 |
| 3 | infinity | 1.595 | air |  |
| 4 | -18 | 1.05 | 1.615 / 26 | element 2, asphere |
| 5 | 5.774 | 1.14 | air | asphere |
| 6 | 16.508 | 1.2 | 1.661 / 20.4 | element 3, asphere |
| 7 | -22.796 | 0.4 | air | asphere |
| 8 | -19.081 | 0.682 | 1.544 / 56 | element 4, asphere |
| 9 | 68.381 | 9.735 | air | asphere |
| 10 | infinity | 0.21 | 1.518 / 64.2 |  |
| 11 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | 0 | -7.21E-03 | 1.59E-03 | -7.01E-04 | 3.2E-04 | -9.64E-05 | 1.64E-05 | -1.17E-06 |
| 5 | 0 | -7.67E-03 | 2.11E-03 | -1.17E-03 | 7.36E-04 | -3.34E-04 | 8.35E-05 | -8.33E-06 |
| 6 | 0 | 5.9E-03 | 6.32E-03 | -8.28E-03 | 8.02E-03 | -5.04E-03 | 2.01E-03 | -4.94E-04 |
| 7 | 0 | -1.06E-03 | 1.55E-02 | -1.91E-02 | 1.75E-02 | -1.01E-02 | 3.64E-03 | -8.05E-04 |
| 8 | 0 | -3.42E-02 | 1.14E-02 | -1.11E-02 | 8.73E-03 | -4.1E-03 | 9.65E-04 | -8.62E-05 |
| 9 | 0 | -2.43E-02 | 3.33E-03 | -1.2E-03 | 6.98E-04 | -3.42E-04 | 8.48E-05 | -8.17E-06 |

| surface | A18 | A20 |
|---|---|---|
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 6.88E-05 | -4.16E-06 |
| 7 | 1.03E-04 | -5.73E-06 |
| 8 | 0 | 0 |
| 9 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 22.363 | mm | 0.0895 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 9.033 | mm | 0.0723 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.99 | mm | 0.0559 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 14.669 | mm | 0.117 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -27.355 | mm | 0.219 | printed | TABLE-US-00019 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 10.945 | mm | 0.0438 | printed | TABLE-US-00019 or the text next to it |
| ih | image height of the chief ray, magnitude | 9.015 deg | 3.58 | mm | 0.0716 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
