# Zoom lens, 14 elements, 12.33 to 23.91 mm, f/3.6 to 4.6

- lens: US8422143B2/embodiment-5
- source: US8422143B2
- example: Numerical Embodiment 5, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.33 to 23.91
- f_number: 3.6 to 4.6
- half_field_deg: 50.6 to 30.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Pentax Ricoh Imaging Company, Ltd. from the patent "Retrofocus wide-angle lens system
and optical instrument provided with the same". It has 14 elements and 3 aspheric surfaces. The
focal length is 12.33 to 23.91 mm at f/3.6 to 4.6, with a half field of 50.6 to 30.5 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d10 | d15 | d21 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 12.33 | 3.6 | 50.6 | 12.24 | 21.01 | 2.2 | 7.7 | 37.907806 |
| 2 | 16.04 | 3.9 | 42.1 | 5.46 | 15.24 | 4.04 | 7.39 | 42.158669 |
| 3 | 23.91 | 4.6 | 30.5 | 3.88 | 4 | 8.9 | 5.6 | 50.341619 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.577 | 1.5 | 1.805 / 34.9 | element 1 |
| 2 | 25.604 | 2 | air | asphere |
| 3 | 36.01 | 1.5 | 1.805 / 46.7 | element 2 |
| 4 | 18.205 | 11.41 | air |  |
| 5 | 402.624 | 1.8 | 1.6461 / 57.2 | element 3 |
| 6 | 25.534 | 3.92 | air | asphere |
| 7 | 39.824 | 3 | 1.84697 / 23.9 | element 4 |
| 8 | 123.764 | d8 | air |  |
| 9 | infinity | 2 | 1.51633 / 64.1 |  |
| 10 | infinity | d10 | air |  |
| 11 | 44.796 | 2.72 | 1.55374 / 43.8 | element 5 |
| 12 | 331.611 | 0.1 | air |  |
| 13 | 27.991 | 3.64 | 1.48749 / 70.2 | element 6 |
| 14 | -19.756 | 1 | 1.80518 / 25.4 | element 7 |
| 15 | -33.364 | d15 | air |  |
| 16 | infinity | 1.5 | air | stop |
| 17 | -33.026 | 2.4 | 1.77194 / 26.4 | element 8 |
| 18 | -10.635 | 1 | 1.7725 / 48.5 | element 9 |
| 19 | 26.496 | 0 | air |  |
| 20 | 23.806 | 1.9 | 1.62489 / 35.5 | element 10 |
| 21 | 167.952 | d21 | air |  |
| 22 | 161.568 | 4.22 | 1.56907 / 71.3 | element 11 |
| 23 | -15.157 | 0.1 | air | asphere |
| 24 | -21.56 | 4.48 | 1.48749 / 70.2 | element 12 |
| 25 | -11.516 | 1 | 1.80518 / 25.4 | element 13 |
| 26 | -37.857 | 0.1 | air |  |
| 27 | -635.386 | 3.14 | 1.57552 / 43 | element 14 |
| 28 | -30.202 | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -2.179E-05 | 2.04E-08 | -2.875E-11 | -3.088E-15 |
| 6 | 0 | 1.127E-05 | -1.572E-07 | 5.429E-10 | -1.22E-12 |
| 23 | 0 | 1.423E-05 | 5.497E-08 | -3.793E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.33 | mm | 0.0493 | printed | TABLE-US-00013 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.91 | mm | 0.152 | printed | TABLE-US-00013 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 50.6 deg, position 1 | 14.24 | mm | 0.285 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 16.04 | mm | 0.0642 | printed | TABLE-US-00013 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 42.16 | mm | 0.169 | printed | TABLE-US-00013 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 42.1 deg, position 2 | 14.24 | mm | 0.285 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 23.91 | mm | 0.0956 | printed | TABLE-US-00013 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 50.34 | mm | 0.201 | printed | TABLE-US-00013 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 30.5 deg, position 3 | 14.24 | mm | 0.285 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
