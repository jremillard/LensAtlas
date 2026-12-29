# Telephoto lens, 4 elements, 22.363 mm, f/3.92

- lens: US12782684B2/embodiment-6
- source: US12782684B2
- example: Embodiment 6, TABLE-US-00011 in text.md
- type: telephoto lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 22.363
- f_number: 3.92
- half_field_deg: 9.02
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 4 elements and 6 aspheric surfaces. The focal length is 22.363 mm at f/3.92, with a half field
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
| 2 | 4.359 | 2.27 | 1.497 / 81.6 | element 1 |
| 3 | 260.033 | 1.723 | air |  |
| 4 | -12.128 | 0.997 | 1.614 / 25.9 | element 2, asphere |
| 5 | 7.038 | 1.1 | air | asphere |
| 6 | -20.183 | 0.95 | 1.661 / 20.4 | element 3, asphere |
| 7 | -6.962 | 0.6 | air | asphere |
| 8 | -18.758 | 0.87 | 1.544 / 56 | element 4, asphere |
| 9 | 73.509 | 2.42 | air | asphere |
| 10 | infinity | 0.21 | 1.518 / 64.2 |  |
| 11 | infinity | 8.17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | 0 | -6.28E-03 | 1.16E-03 | -4.79E-04 | 2.96E-04 | -1.08E-04 | 2.01E-05 | -1.46E-06 |
| 5 | 0 | -7.15E-03 | 1.47E-03 | -1.15E-03 | 8.62E-04 | -3.42E-04 | 6.64E-05 | -4.86E-06 |
| 6 | 0 | -1.23E-04 | 1.85E-04 | -3.72E-04 | 1.89E-04 | -6.64E-05 | 9.74E-06 | 0 |
| 7 | 0 | -2.15E-03 | 8.24E-04 | -2.27E-04 | -5.01E-05 | 3.8E-05 | -1.61E-05 | 4.85E-06 |
| 8 | 0 | -2.02E-02 | 2.59E-04 | 1.26E-03 | -8.82E-04 | 2.33E-04 | -2.27E-05 | 0 |
| 9 | 0 | -1.57E-02 | 2.25E-03 | -6.55E-04 | 1.42E-04 | -1.63E-05 | 6.94E-07 | 0 |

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
| f | focal length |  | 22.363 | mm | 0.0895 | printed | TABLE-US-00011 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 8.894 | mm | 0.0712 | printed | TABLE-US-00011 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.101 | mm | 0.0568 | printed | TABLE-US-00011 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 15.637 | mm | 0.125 | printed | TABLE-US-00011 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -27.386 | mm | 0.219 | printed | TABLE-US-00011 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 10.8 | mm | 0.051 | printed | TABLE-US-00011 or the text next to it |
| ih | image height of the chief ray, magnitude | 9.02 deg | 3.58 | mm | 0.0716 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
