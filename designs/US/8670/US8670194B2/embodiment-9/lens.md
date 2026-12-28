# Camera lens, 7 elements, 14.324 mm, f/2.48

- lens: US8670194B2/embodiment-9
- source: US8670194B2
- example: Embodiment 9, TABLE-US-00025 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.324
- f_number: 2.48
- half_field_deg: 37.63
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Panasonic Corporation from the patent "Single focal length lens system,
interchangeable lens apparatus and camera system". It has 7 elements and 3 aspheric surfaces. The
focal length is 14.324 mm at f/2.48, with a half field of 37.63 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.6271 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.5518 | 0.5 | 1.48749 / 70.4 | element 1 |
| 2 | 8.0633 | 5.1633 | air |  |
| 3 | -58.3081 | 0.5 | 1.48749 / 70.4 | element 2 |
| 4 | 12.5648 | 2.1065 | 1.83481 / 42.7 | element 3 |
| 5 | -44.7621 | 0.8978 | air |  |
| 6 | infinity | 2.5 | air | stop |
| 7 | infinity | 2.6414 | air |  |
| 8 | -6.6206 | 0.5 | 1.78472 / 25.7 | element 4 |
| 9 | -210.765 | 2.5165 | 1.772 / 50 | element 5 |
| 10 | -7.5955 | 1.9168 | air | conic |
| 11 | 33.1892 | 2.9546 | 1.772 / 50 | element 6, asphere |
| 12 | -16.4888 | 1.2 | air | asphere |
| 13 | -22.2666 | 0.7 | 1.80359 / 40.8 | element 7, asphere |
| 14 | -99.9174 | 14.802195 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | -0.119 | 0 | 0 | 0 | 0 |
| 11 | 0 | -5.59E-06 | -1.27E-06 | 2.7E-08 | -1.75E-10 |
| 12 | 0 | 1.53E-04 | -3.17E-06 | 4.67E-08 | -2.88E-10 |
| 13 | 0 | 1.11E-04 | -2.04E-06 | 2.35E-08 | -1.7E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.3237 | mm | 0.0573 | printed | TABLE-US-00025 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 14.8021 | mm | 0.0592 | printed | TABLE-US-00025 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.6271 deg | 10 | mm | 0.2 | printed | TABLE-US-00025 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
