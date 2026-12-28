# Camera lens, 14 elements, 97.62 mm, f/2.92

- lens: US11256062B2/example-2
- source: US11256062B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 97.62
- f_number: 2.92
- half_field_deg: 12.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus".
It has 14 elements and 2 aspheric surfaces. The focal length is 97.62 mm at f/2.92, with a half
field of 12.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.942 | 6.92 | 1.497 / 81.5 | element 1 |
| 2 | 436.947 | 0.12 | air |  |
| 3 | 65.294 | 1.6 | 1.89286 / 20.4 | element 2 |
| 4 | 37.377 | 0.14 | air |  |
| 5 | 35.679 | 5.7 | 1.58313 / 59.4 | element 3, asphere |
| 6 | -220.264 | 1.69 | air | asphere |
| 7 | 73.559 | 1.1 | 1.59349 / 67 | element 4 |
| 8 | 26.95 | 4.2 | air |  |
| 9 | -86.908 | 1.1 | 1.804 / 46.5 | element 5 |
| 10 | 33.422 | 2.57 | 1.95906 / 17.5 | element 6 |
| 11 | 70.271 | 18.27 | air |  |
| 12 | infinity | 1.03 | air | stop |
| 13 | 60.792 | 6.67 | 1.497 / 81.5 | element 7 |
| 14 | -27.31 | 0.99 | 1.673 / 38.3 | element 8 |
| 15 | -65.219 | 2.14 | air |  |
| 16 | -88.779 | 2.15 | 1.881 / 40.1 | element 9 |
| 17 | -52.824 | 19.86 | air |  |
| 18 | 46.556 | 1 | 1.95375 / 32.3 | element 10 |
| 19 | 22.998 | 5.8 | 1.755 / 52.3 | element 11 |
| 20 | -336.342 | 1 | air |  |
| 21 | 1033.026 | 1 | 1.48749 / 70.2 | element 12 |
| 22 | 33.675 | 12.14 | air |  |
| 23 | -30.124 | 1.45 | 1.497 / 81.5 | element 13 |
| 24 | 53.591 | 0.14 | air |  |
| 25 | 39.693 | 5.57 | 1.51742 / 52.4 | element 14 |
| 26 | -952.39 | 18.86 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -2.49717E-06 | -3.58259E-09 | 9.47256E-13 | -3.03188E-15 |
| 6 | 0 | 3.03399E-06 | -4.06178E-09 | 9.02518E-12 | -9.90183E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 97.62 | mm | 0.39 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 18.86 | mm | 0.0754 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 12.5 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
