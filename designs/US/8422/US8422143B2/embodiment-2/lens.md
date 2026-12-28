# Wide-angle lens, 14 elements, 25.71 mm, f/4.1

- lens: US8422143B2/embodiment-2
- source: US8422143B2
- example: Numerical Embodiment 2, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 25.71
- f_number: 4.1
- half_field_deg: 54.7
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Pentax Ricoh Imaging Company, Ltd. from the patent "Retrofocus wide-angle lens
system and optical instrument provided with the same". It has 14 elements and 3 aspheric surfaces.
The focal length is 25.71 mm at f/4.1, with a half field of 54.7 degrees.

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
| 1 | 58.874 | 3 | 1.83481 / 42.7 | element 1 |
| 2 | 26.785 | 14.69 | air |  |
| 3 | 48.991 | 4 | 1.8061 / 40.7 | element 2, asphere |
| 4 | 26.493 | 14.47 | air |  |
| 5 | -71.737 | 2.5 | 1.618 / 63.4 | element 3 |
| 6 | 71.737 | 2.34 | air |  |
| 7 | 184.266 | 9.33 | 1.6727 / 32.2 | element 4 |
| 8 | -30.158 | 2.5 | 1.84666 / 23.8 | element 5 |
| 9 | 149.776 | 1.66 | air |  |
| 10 | 61.757 | 0.2 | 1.52972 / 42.7 | element 6, asphere |
| 11 | 75.302 | 10.16 | 1.58267 / 46.6 | element 7 |
| 12 | -34.896 | 13.05 | air |  |
| 13 | infinity | 3 | 1.51633 / 64.1 |  |
| 14 | infinity | 5 | air |  |
| 15 | 47.152 | 3.89 | 1.84666 / 23.8 | element 8 |
| 16 | -94.756 | 1.5 | 1.51742 / 52.2 | element 9 |
| 17 | 38.948 | 5 | air |  |
| 18 | infinity | 12.79 | air | stop |
| 19 | 28.083 | 4.4 | 1.4586 / 90.2 | element 10 |
| 20 | -64.295 | 1.5 | 1.834 / 37.3 | element 11 |
| 21 | 25.283 | 8.12 | 1.48749 / 70.4 | element 12 |
| 22 | -40.321 | 0.95 | air |  |
| 23 | -86.642 | 1.5 | 1.90366 / 31.3 | element 13 |
| 24 | 39.9 | 7.73 | 1.58913 / 61.2 | element 14 |
| 25 | -32.524 | 60.490762 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 8.062E-06 | -2.103E-09 | 7.168E-12 |
| 10 | 0 | -9.285E-06 | 9.335E-09 | -4.413E-12 |
| 25 | 0 | 4.918E-06 | 2.318E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 25.71 | mm | 0.103 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 60.49 | mm | 0.242 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 54.7 deg | 34.85 | mm | 0.697 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
