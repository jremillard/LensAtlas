# Zoom lens, 13 elements, 4.65 to 70.5 mm, f/3.39 to 6.12

- lens: US8675100B2/embodiment-3
- source: US8675100B2
- example: Embodiment 3, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.65 to 70.5
- f_number: 3.39 to 6.12
- half_field_deg: 42.33 to 3.11
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 13 elements and 8 aspheric surfaces. The focal length is 4.65 to 70.5 mm at f/3.39 to 6.12,
with a half field of 42.33 to 3.11 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d13 | d19 | d21 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.65 | 3.3903 | 42.3265 | 0.3 | 18.4975 | 1.8191 | 3.1757 | 6.4917 | 2.7212 | 0.479179 |
| 2 | 18.6001 | 4.68745 | 11.9014 | 13.2756 | 5.6765 | 0.3 | 8.3407 | 3.5318 | 7.5786 | 0.51122 |
| 3 | 70.4998 | 6.12369 | 3.1099 | 24.3919 | 1.1483 | 0.3 | 11.9271 | 7.9963 | 3.5271 | 0.458534 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.3467 | 0.75 | 1.84666 / 23.8 | element 1 |
| 2 | 30.6721 | 0.01 | 1.56732 / 42.8 | element 2 |
| 3 | 30.6721 | 2.8196 | 1.497 / 81.6 | element 3 |
| 4 | -136.7907 | 0.15 | air |  |
| 5 | 23.7955 | 1.8693 | 1.72916 / 54.7 | element 4 |
| 6 | 58.2105 | d6 | air |  |
| 7 | 33.5586 | 0.3 | 1.85135 / 40.1 | element 5, asphere |
| 8 | 5.3517 | 3.4387 | air | asphere |
| 9 | -10.8251 | 0.3 | 1.713 / 53.9 | element 6 |
| 10 | 34.1737 | 0.1699 | air |  |
| 11 | 15.5761 | 1.2673 | 1.94595 / 18 | element 7 |
| 12 | -503.6663 | d12 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 5.2674 | 3.1967 | 1.52501 / 70.3 | element 8, asphere |
| 15 | -10.9232 | 0.3 | air | asphere |
| 16 | -50 | 0.837 | 1.6968 / 55.5 | element 9 |
| 17 | -11.8639 | 0.01 | 1.56732 / 42.8 | element 10 |
| 18 | -11.8639 | 0.4 | 1.684 / 31.3 | element 11 |
| 19 | 15.9157 | d19 | air | asphere |
| 20 | 121.6268 | 0.5 | 1.684 / 31.3 | element 12 |
| 21 | 11.2593 | d21 | air | asphere |
| 22 | 10.7866 | 2.2608 | 1.52501 / 70.3 | element 13, asphere |
| 23 | -35.7606 | d23 | air | asphere |
| 24 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 0 | -8.16586E-05 | 4.93525E-07 | -4.71059E-08 | 6.04514E-10 | 0 |
| 8 | 0 | -1.06644E-04 | -1.32278E-05 | 9.85494E-07 | -4.27628E-08 | 0 |
| 14 | 0 | -2.98911E-04 | -2.76757E-05 | 6.0574E-08 | -2.69111E-07 | 0 |
| 15 | 0 | 1.43528E-04 | -5.06916E-05 | -1.9411E-06 | 0 | 0 |
| 19 | 0 | 1.53349E-03 | 9.73212E-05 | 4.19851E-06 | 1.71434E-08 | 0 |
| 21 | 0 | 4.32105E-05 | 8.58735E-06 | -1.29261E-06 | 5.75642E-08 | 0 |
| 22 | 0 | -6.24838E-04 | 4.67785E-05 | -3.02859E-06 | 9.39984E-08 | -1.8668E-09 |
| 23 | 0 | -6.5883E-04 | 2.9074E-05 | -9.01156E-07 | -8.78842E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.65 | mm | 0.0186 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.4796 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.3265 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 18.6001 | mm | 0.0744 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.51207 | mm | 0.0093 | printed | TABLE-US-00007 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 11.9014 deg, position 2 | 3.902 | mm | 0.078 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 70.4998 | mm | 0.282 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.46063 | mm | 0.0352 | printed | TABLE-US-00007 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.1099 deg, position 3 | 3.902 | mm | 0.078 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
