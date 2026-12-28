# Zoom lens, 15 elements, 14.4 to 43.693 mm, f/3.63 to 5.67

- lens: US8004585B2/embodiment-4
- source: US8004585B2
- example: Embodiment 4, TABLE-US-00014 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.4 to 43.693
- f_number: 3.63 to 5.67
- half_field_deg: 40.45 to 14.16
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 15 elements and one aspheric surface. The focal length is 14.4
to 43.693 mm at f/3.63 to 5.67, with a half field of 40.45 to 14.16 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 14.4002 | 3.62531 | 40.4543 | 0.54 | 3.1685 | 11.3296 | 15.070026 |
| 2 | 25.083 | 4.79832 | 24.6084 | 4.3311 | 2.6924 | 4.4773 | 26.581975 |
| 3 | 43.6932 | 5.66523 | 14.1553 | 20.6494 | 3.7256 | 1.6 | 32.150295 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.5872 | 1.2 | 1.84666 / 23.8 | element 1 |
| 2 | 24.9841 | 0.01 | 1.56732 / 42.8 | element 2 |
| 3 | 24.9841 | 7.2796 | 1.8042 / 46.5 | element 3 |
| 4 | 148.9323 | d4 | air |  |
| 5 | 44.2338 | 0.7 | 1.90366 / 31.3 | element 4 |
| 6 | 9.2005 | 4.9448 | air |  |
| 7 | -35.0315 | 0.7 | 1.8042 / 46.5 | element 5 |
| 8 | 22.981 | 0.1843 | air |  |
| 9 | 17.0296 | 3.4151 | 1.92286 / 20.9 | element 6 |
| 10 | -37.7114 | d10 | air |  |
| 11 | -20.2523 | 0.7 | 1.82386 / 32 | element 7 |
| 12 | -105.3017 | d12 | air |  |
| 13 | -196.545 | 1.4454 | 1.8042 / 46.5 | element 8 |
| 14 | -38.6081 | 1.1 | air |  |
| 15 | 18.4086 | 2.9349 | 1.744 / 44.9 | element 9 |
| 16 | -14.2272 | 0.01 | 1.56732 / 42.8 | element 10 |
| 17 | -14.2272 | 0.8138 | 1.84666 / 23.8 | element 11 |
| 18 | -161.4567 | 1.1 | air |  |
| 19 | infinity | 13.8974 | air | stop |
| 20 | 33.3753 | 3.5648 | 1.51443 / 63.3 | element 12, asphere |
| 21 | -10.1443 | 0.01 | 1.56732 / 42.8 | element 13 |
| 22 | -10.1443 | 0.7 | 1.8061 / 33.3 | element 14 |
| 23 | 75.4774 | 0.5091 | air |  |
| 24 | 27.5134 | 2.3752 | 1.84666 / 23.8 | element 15 |
| 25 | -500 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 20 | 0 | -4.64962E-05 | -1.26354E-07 | 7.29053E-09 | -1.62407E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.4002 | mm | 0.0576 | printed | TABLE-US-00014 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 15.06999 | mm | 0.0603 | printed | TABLE-US-00014 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.4543 deg, position 1 | 11 | mm | 0.22 | printed | TABLE-US-00014 or the text next to it |
| f_2 | focal length | position 2 | 25.083 | mm | 0.1 | printed | TABLE-US-00014 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 26.58189 | mm | 0.106 | printed | TABLE-US-00014 or the text next to it |
| f_3 | focal length | position 3 | 43.6932 | mm | 0.175 | printed | TABLE-US-00014 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 32.15024 | mm | 0.129 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, conic
  constants.
