# Zoom lens, 6 elements, 4.7 to 22.2 mm, f/3.5 to 6

- lens: US8498057B2/embodiment-7
- source: US8498057B2
- example: Numerical Embodiment 7, TABLE-US-00025 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.7 to 22.2
- f_number: 3.5 to 6
- half_field_deg: 42.5 to 10.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Zoom lens system and electronic imaging apparatus".
It has 6 elements and 6 aspheric surfaces. The focal length is 4.7 to 22.2 mm at f/3.5 to 6, with a
half field of 42.5 to 10.4 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 4.7 | 3.5 | 42.5 | 16.66 | 2.859 | 3.75 | 0.589218 |
| 2 | 10 | 5.3 | 22.6 | 6.128 | 10.219 | 2.676 | 0.58693 |
| 3 | 22.2 | 6 | 10.4 | 0.418 | 23.391 | 1.8 | 0.582484 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -135.883 | 0.7 | 1.72916 / 54.7 | element 1 |
| 2 | 6.777 | 2.025 | air |  |
| 3 | 16.29 | 1.93 | 1.6355 / 23.9 | element 2, asphere |
| 4 | 91.631 | d4 | air | asphere |
| 5 | infinity | 0.65 | air | stop |
| 6 | 6.486 | 2.28 | 1.883 / 40.8 | element 3 |
| 7 | -19.667 | 0.74 | 2.00272 / 19.3 | element 4 |
| 8 | 53.847 | 0.679 | air |  |
| 9 | 7.624 | 1 | 1.6355 / 23.9 | element 5, asphere |
| 10 | 4.575 | d10 | air | asphere |
| 11 | 51.619 | 1.83 | 1.54358 / 55.7 | element 6, asphere |
| 12 | -12.118 | d12 | air | asphere |
| 13 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.56 | air |  |
| 15 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -1.174E-04 | 5.039E-07 | 2.271E-07 | -6.072E-09 |
| 4 | 0 | -3.576E-04 | -4.429E-06 | 3.568E-07 | -1.108E-08 |
| 9 | 3.129 | -1.283E-03 | -1.059E-04 | -3.405E-07 | -5.529E-07 |
| 10 | -0.021 | 1.161E-03 | 2.788E-05 | -7.9E-06 | 3.064E-07 |
| 11 | 0 | 5.854E-04 | -3.847E-05 | 3.002E-06 | -7.604E-08 |
| 12 | 0 | 1.064E-03 | -6.464E-05 | 4.366E-06 | -1.052E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.7 | mm | 0.051 | printed | TABLE-US-00025 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.59 | mm | 0.006 | printed | TABLE-US-00025 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.5 deg, position 1 | 3.59 | mm | 0.0718 | printed | TABLE-US-00025 or the text next to it |
| f_2 | focal length | position 2 | 10 | mm | 0.051 | printed | TABLE-US-00025 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.59 | mm | 0.006 | printed | TABLE-US-00025 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 22.6 deg, position 2 | 4.08 | mm | 0.0816 | printed | TABLE-US-00025 or the text next to it |
| f_3 | focal length | position 3 | 22.2 | mm | 0.0888 | printed | TABLE-US-00025 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.59 | mm | 0.0111 | printed | TABLE-US-00025 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 10.4 deg, position 3 | 4.08 | mm | 0.0816 | printed | TABLE-US-00025 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
