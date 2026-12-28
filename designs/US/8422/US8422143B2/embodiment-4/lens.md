# Wide-angle lens, 15 elements, 25.67 mm, f/4.1

- lens: US8422143B2/embodiment-4
- source: US8422143B2
- example: Numerical Embodiment 4, TABLE-US-00010 in text.md
- type: wide-angle lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 25.67
- f_number: 4.1
- half_field_deg: 54.7
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Pentax Ricoh Imaging Company, Ltd. from the patent "Retrofocus wide-angle lens
system and optical instrument provided with the same". It has 15 elements and 3 aspheric surfaces.
The focal length is 25.67 mm at f/4.1, with a half field of 54.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 54.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.443 | 3 | 1.83481 / 42.7 | element 1 |
| 2 | 28.278 | 15.06 | air |  |
| 3 | 55.215 | 3.3 | 1.7725 / 49.6 | element 2 |
| 4 | 37.141 | 0.2 | 1.52972 / 42.7 | element 3 |
| 5 | 26.856 | 6.88 | air | asphere |
| 6 | 37.116 | 2.8 | 1.58913 / 61.2 | element 4 |
| 7 | 24.641 | 0.2 | 1.52972 / 42.7 | element 5 |
| 8 | 25.017 | 13.1 | air | asphere |
| 9 | -86.709 | 14.18 | 1.80459 / 46.5 | element 6 |
| 10 | -24.67 | 2.5 | 1.834 / 37.3 | element 7 |
| 11 | infinity | 7.05 | 1.73596 / 43 | element 8 |
| 12 | -41.739 | 5.6 | air |  |
| 13 | infinity | 3 | 1.90366 / 31.3 |  |
| 14 | infinity | 19 | air |  |
| 15 | 46.534 | 5.16 | 1.69181 / 30.5 | element 9 |
| 16 | -26.627 | 3.5 | 1.69306 / 48.4 | element 10 |
| 17 | 93.069 | 2 | air |  |
| 18 | infinity | 10.27 | air | stop |
| 19 | 26.36 | 6.44 | 1.4586 / 90.2 | element 11 |
| 20 | -67.028 | 1.5 | 1.8061 / 33.3 | element 12 |
| 21 | 21.733 | 7.27 | 1.48749 / 70.4 | element 13 |
| 22 | -31.808 | 0.3 | air |  |
| 23 | -841.652 | 1.5 | 1.83481 / 42.7 | element 14 |
| 24 | 28.353 | 5.78 | 1.58913 / 61.2 | element 15 |
| 25 | -94.711 | 60.461018 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | -2.548E-05 | 2.528E-08 | -1.908E-11 |
| 8 | 0 | 1.846E-05 | -3.342E-08 | -4.296E-11 |
| 25 | 0 | 6.347E-06 | -3.052E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 25.67 | mm | 0.103 | printed | TABLE-US-00010 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 60.45 | mm | 0.242 | printed | TABLE-US-00010 or the text next to it |
| ih | image height of the chief ray, magnitude | 54.7 deg | 34.85 | mm | 0.697 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
