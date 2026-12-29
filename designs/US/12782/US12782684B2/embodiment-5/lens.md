# Telephoto lens, 4 elements, 22.364 mm, f/3.92

- lens: US12782684B2/embodiment-5
- source: US12782684B2
- example: Embodiment 5, TABLE-US-00009 in text.md
- type: telephoto lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 22.364
- f_number: 3.92
- half_field_deg: 9.02
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 4 elements and 6 aspheric surfaces. The focal length is 22.364 mm at f/3.92, with a half field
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
- Half field: 9.02 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 4.252 | 2.156 | 1.497 / 81.6 | element 1 |
| 3 | 77.008 | 1.842 | air |  |
| 4 | -7.713 | 0.761 | 1.614 / 25.9 | element 2, asphere |
| 5 | 10.048 | 1.2 | air | asphere |
| 6 | -22.057 | 0.8 | 1.661 / 20.4 | element 3, asphere |
| 7 | -7.14 | 0.4 | air | asphere |
| 8 | 49.525 | 0.73 | 1.544 / 56 | element 4, asphere |
| 9 | 12.919 | 2.42 | air | asphere |
| 10 | infinity | 0.21 | 1.518 / 64.2 |  |
| 11 | infinity | 8.79 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | 0 | -2.73E-03 | 1.33E-03 | -6.36E-04 | 3.27E-04 | -1.11E-04 | 2.01E-05 | -1.46E-06 |
| 5 | 0 | -2.28E-03 | 1.36E-03 | -1.18E-03 | 8.58E-04 | -3.42E-04 | 6.64E-05 | -4.86E-06 |
| 6 | 0 | 3.19E-03 | -4.67E-04 | -3.2E-04 | 1.58E-04 | -6.64E-05 | 9.74E-06 | 0 |
| 7 | 0 | -5.46E-04 | 9.46E-04 | -4.63E-04 | -3.22E-05 | 3.8E-05 | -1.61E-05 | 4.85E-06 |
| 8 | 0 | -2.52E-02 | 1.51E-03 | 9.73E-04 | -8.37E-04 | 2.33E-04 | -2.27E-05 | 0 |
| 9 | 0 | -2.12E-02 | 3.1E-03 | -7.3E-04 | 1.48E-04 | -1.63E-05 | 6.94E-07 | 0 |

| surface | A18 | A20 |
|---|---|---|
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | -7.21E-07 | 4.1E-08 |
| 8 | 0 | 0 |
| 9 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 22.364 | mm | 0.0895 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 8.967 | mm | 0.0717 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.981 | mm | 0.0558 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 15.646 | mm | 0.125 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -32.364 | mm | 0.259 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 11.42 | mm | 0.0457 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 9.02 deg | 3.58 | mm | 0.0716 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
