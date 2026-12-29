# Telephoto lens, 4 elements, 22.366 mm, f/3.92

- lens: US12782684B2/embodiment-7
- source: US12782684B2
- example: Embodiment 7, TABLE-US-00013 in text.md
- type: telephoto lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 22.366
- f_number: 3.92
- half_field_deg: 9.02
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 4 elements and 6 aspheric surfaces. The focal length is 22.366 mm at f/3.92, with a half field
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
| 2 | 4.389 | 2.27 | 1.497 / 81.6 | element 1 |
| 3 | 373.62 | 1.735 | air |  |
| 4 | -11.879 | 0.988 | 1.615 / 26 | element 2, asphere |
| 5 | 7.139 | 1.15 | air | asphere |
| 6 | -16.901 | 0.916 | 1.661 / 20.4 | element 3, asphere |
| 7 | -6.454 | 0.65 | air | asphere |
| 8 | -21.86 | 0.8 | 1.544 / 56 | element 4, asphere |
| 9 | 42.575 | 5 | air | asphere |
| 10 | infinity | 0.21 | 1.518 / 64.2 |  |
| 11 | infinity | 5.59 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | 0 | -6.12E-03 | 1.17E-03 | -5.02E-04 | 2.97E-04 | -1.07E-04 | 2.01E-05 | -1.48E-06 |
| 5 | 0 | -6.78E-03 | 1.36E-03 | -1.17E-03 | 8.46E-04 | -3.44E-04 | 7.05E-05 | -5.47E-06 |
| 6 | 0 | -2.26E-03 | 4.36E-03 | -4.53E-03 | 2.05E-03 | -5.2E-04 | 5.74E-05 | 0 |
| 7 | 0 | -4.14E-03 | 1.01E-02 | -1.43E-02 | 1.32E-02 | -8.53E-03 | 3.62E-03 | -9.54E-04 |
| 8 | 0 | -1.98E-02 | 3.97E-03 | -1.91E-03 | 3.77E-04 | -4.88E-05 | 6.38E-06 | 0 |
| 9 | 0 | -1.66E-02 | 4.24E-03 | -2.2E-03 | 7.53E-04 | -1.47E-04 | 1.25E-05 | 0 |

| surface | A18 | A20 |
|---|---|---|
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 1.42E-04 | -9.02E-06 |
| 8 | 0 | 0 |
| 9 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 22.366 | mm | 0.0895 | printed | TABLE-US-00013 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 8.917 | mm | 0.0713 | printed | TABLE-US-00013 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.11 | mm | 0.0569 | printed | TABLE-US-00013 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 15.268 | mm | 0.122 | printed | TABLE-US-00013 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -26.442 | mm | 0.212 | printed | TABLE-US-00013 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 10.8 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |
| ih | image height of the chief ray, magnitude | 9.02 deg | 3.58 | mm | 0.0716 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
