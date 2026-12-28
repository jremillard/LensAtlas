# Zoom lens, 11 elements, 14.6 to 40.83 mm, f/3.6 to 5.67

- lens: US8625202B2/embodiment-1
- source: US8625202B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.6 to 40.83
- f_number: 3.6 to 5.67
- half_field_deg: 39.67 to 15.04
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, lens barrel, interchangeable
lens apparatus and camera system". It has 11 elements and 7 aspheric surfaces. The focal length is
14.6 to 40.83 mm at f/3.6 to 5.67, with a half field of 39.67 to 15.04 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d11 | d16 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 14.5995 | 3.60125 | 39.6692 | 0.8029 | 10.8177 | 8.0384 | 4.378 | 0.8166 | 15.062993 |
| 2 | 24.4203 | 5.22929 | 24.5854 | 5.5026 | 6.1193 | 4.1859 | 7.4424 | 1.6035 | 15.051643 |
| 3 | 40.8301 | 5.66532 | 15.0405 | 9.6985 | 1.9271 | 0.7306 | 11.6594 | 0.838 | 15.03325 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.5531 | 0.9 | 1.84666 / 23.8 | element 1 |
| 2 | 23.1785 | 0.4574 | air |  |
| 3 | 15.1989 | 6.0005 | 1.75234 / 51.5 | element 2, asphere |
| 4 | -322.2588 | d4 | air |  |
| 5 | -298.4173 | 0.5 | 1.883 / 40.8 | element 3, asphere |
| 6 | 7.1898 | 2.7052 | air | asphere |
| 7 | 11.1907 | 1.7429 | 1.94595 / 18 | element 4 |
| 8 | 16.1135 | d8 | air |  |
| 9 | 56.4709 | 1.0783 | 1.79883 / 25.1 | element 5 |
| 10 | -146.6867 | 1 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 11.3876 | 3.1943 | 1.63818 / 59.2 | element 6, asphere |
| 13 | -29.1157 | 0.1068 | air | asphere |
| 14 | 18.6917 | 2.0271 | 1.70394 / 55.7 | element 7 |
| 15 | -101.438 | 0.5 | 1.83173 / 28.3 | element 8 |
| 16 | 8.7202 | d16 | air |  |
| 17 | -40.2917 | 0.6858 | 1.82314 / 31.1 | element 9, asphere |
| 18 | -303.0634 | 0.2 | air | asphere |
| 19 | 2331.7542 | 2.9779 | 1.63625 / 57 | element 10 |
| 20 | -17.2414 | d20 | air |  |
| 21 | 600 | 0.7 | 1.84666 / 23.8 | element 11 |
| 22 | 600 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | -2.053E-05 | -1.05378E-07 | 1.38283E-10 | -1.86247E-12 | -4.27288E-15 |
| 5 | 0 | -1.55763E-05 | -2.60913E-07 | 1.97249E-08 | -3.50189E-10 | 2.04222E-12 |
| 6 | 0 | -2.11629E-04 | -4.41843E-07 | -2.11013E-07 | 6.43873E-09 | -1.12806E-10 |
| 12 | 0 | -6.15501E-05 | 1.5277E-06 | -7.65651E-08 | 1.04526E-09 | 7.11156E-12 |
| 13 | 0 | 8.70527E-05 | 2.69854E-06 | -1.38294E-07 | 2.33842E-09 | 0 |
| 17 | 0 | -2.95589E-04 | 3.06843E-06 | -1.12097E-07 | 2.73955E-09 | -3.24392E-11 |
| 18 | 0 | -2.4196E-04 | 6.57528E-07 | 2.2609E-08 | -4.49845E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.5995 | mm | 0.0584 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 15.06331 | mm | 0.0603 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.6692 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 24.4203 | mm | 0.0977 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 15.05219 | mm | 0.0602 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 40.8301 | mm | 0.163 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 15.03427 | mm | 0.0601 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
