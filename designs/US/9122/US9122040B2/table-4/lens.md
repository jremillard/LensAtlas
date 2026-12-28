# Wide-angle lens, 12 elements, 4.28 mm, f/1.4

- lens: US9122040B2/table-4
- source: US9122040B2
- example: Table 4, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.28
- f_number: 1.4
- half_field_deg: 50.8
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by RICOH IMAGING COMPANY, LTD. from the patent "Superwide-angle lens system". It
has 12 elements and 4 aspheric surfaces. The focal length is 4.28 mm at f/1.4, with a half field of
50.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.155 | 2 | 1.7433 / 49.3 | element 1, asphere |
| 2 | 10.653 | 9.683 | air | asphere |
| 3 | 52.398 | 1.2 | 1.83481 / 42.7 | element 2 |
| 4 | 8.057 | 2.292 | air |  |
| 5 | 27.93 | 3.725 | 1.76182 / 26.6 | element 3 |
| 6 | -12.554 | 1.2 | 1.618 / 63.4 | element 4 |
| 7 | 64.216 | 2.49 | air |  |
| 8 | -10.2 | 1.2 | 1.92286 / 20.9 | element 5 |
| 9 | -17.579 | 0.05 | air |  |
| 10 | 182.905 | 4.465 | 1.48749 / 70.4 | element 6 |
| 11 | -10.556 | 0.264 | air |  |
| 12 | 14.453 | 3.202 | 1.70154 / 41.2 | element 7 |
| 13 | -119.41 | 1.8 | air |  |
| 14 | infinity | 3.755 | air | stop |
| 15 | -9.413 | 0.8 | 1.6727 / 32.2 | element 8 |
| 16 | 6.823 | 3.121 | 1.497 / 81.6 | element 9 |
| 17 | -32.893 | 0.1 | air |  |
| 18 | 15.69 | 4.228 | 1.85135 / 40.1 | element 10, asphere |
| 19 | -11.315 | 0.8 | air | asphere |
| 20 | 30.711 | 0.8 | 1.90366 / 31.3 | element 11 |
| 21 | 6.671 | 3.879 | 1.48749 / 70.4 | element 12 |
| 22 | -26.371 | 3.5 | air |  |
| 23 | infinity | 1.1 | 1.51633 / 64.1 |  |
| 24 | infinity | 2.425141 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 3.523E-05 | -1.923E-07 | 6.168E-10 | 4.222E-13 |
| 2 | 0 | -4.548E-05 | -3.101E-07 | -4.656E-09 | 0 |
| 18 | 0 | -1.886E-04 | -4.69E-07 | 3.141E-08 | 0 |
| 19 | 0 | 1.764E-04 | -3.255E-06 | 3.383E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.28 | mm | 0.0171 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 2.43 | mm | 0.00972 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 50.8 deg | 5 | mm | 0.1 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
