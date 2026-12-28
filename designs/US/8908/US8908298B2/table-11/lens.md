# Zoom lens, 17 elements, 16.48 to 67.9 mm, f/4.1

- lens: US8908298B2/table-11
- source: US8908298B2
- example: Table 11, TABLE-US-00011 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.48 to 67.9
- f_number: 4.1
- half_field_deg: 42 to 11.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Pentax Ricoh Imaging Company, Ltd. from the patent "Zoom lens system and electronic
imaging apparatus using the same". It has 17 elements and 3 aspheric surfaces. The focal length is
16.48 to 67.9 mm at f/4.1, with a half field of 42 to 11.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d22 | d25 | d30 |
|---|---|---|---|---|---|---|---|---|
| 1 | 16.48 | 4.1 | 42 | 3.1 | 15.25 | 2.35 | 18.25 | 43.026112 |
| 2 | 34.99 | 4.1 | 22.1 | 6.588 | 4.713 | 13.393 | 7.207 | 59.312023 |
| 3 | 67.9 | 4.1 | 11.6 | 36.002 | 2.1 | 18.419 | 2.18 | 70.653984 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 681.184 | 1.8 | 1.84666 / 23.8 | element 1 |
| 2 | 123.356 | 4.977 | 1.6968 / 55.5 | element 2 |
| 3 | -1150.833 | 0.1 | air |  |
| 4 | 57.158 | 3.702 | 1.72916 / 54.7 | element 3 |
| 5 | 129.446 | d5 | air |  |
| 6 | 62.744 | 0.08 | 1.527 / 43.7 | element 4, asphere |
| 7 | 49.96 | 1.2 | 1.883 / 40.8 | element 5 |
| 8 | 14 | 6.951 | air |  |
| 9 | -34.033 | 1.2 | 1.83481 / 42.7 | element 6 |
| 10 | 27.582 | 0.201 | air |  |
| 11 | 25.564 | 7.335 | 1.64524 / 33.5 | element 7 |
| 12 | -21.922 | 2.373 | air |  |
| 13 | -24.993 | 1 | 1.80061 / 47 | element 8 |
| 14 | -154.434 | d14 | air |  |
| 15 | infinity | 0.007 | air | stop |
| 16 | 68.863 | 1.159 | 1.497 / 81.6 | element 9 |
| 17 | 84.777 | 0.104 | air |  |
| 18 | 26.154 | 1 | 1.84699 / 23.8 | element 10 |
| 19 | 18.248 | 6.939 | 1.48749 / 70.2 | element 11 |
| 20 | -105.82 | 0.148 | air |  |
| 21 | 33.129 | 4.871 | 1.59198 / 40.9 | element 12, asphere |
| 22 | -53.42 | d22 | air |  |
| 23 | -47.539 | 3.46 | 1.847 / 23.8 | element 13 |
| 24 | -16.082 | 1 | 1.80241 / 46.6 | element 14 |
| 25 | 42.956 | d25 | air |  |
| 26 | 83.795 | 5.074 | 1.497 / 81.6 | element 15 |
| 27 | -24.969 | 0.1 | air | asphere |
| 28 | 82.991 | 6.933 | 1.497 / 81.6 | element 16 |
| 29 | -18.08 | 1.1 | 1.84699 / 25.4 | element 17 |
| 30 | -57.049 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 2.044E-05 | -7.446E-08 | 2.799E-10 | -6.811E-13 |
| 21 | 0 | -1.28E-05 | 3.282E-10 | 0 | 0 |
| 27 | 0 | -1.422E-06 | 4.702E-09 | -7.839E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.48 | mm | 0.0659 | printed | TABLE-US-00011 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 43.03 | mm | 0.172 | printed | TABLE-US-00011 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.0 deg, position 1 | 14.24 | mm | 0.285 | printed | TABLE-US-00011 or the text next to it |
| f_2 | focal length | position 2 | 34.99 | mm | 0.14 | printed | TABLE-US-00011 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 59.31 | mm | 0.237 | printed | TABLE-US-00011 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 22.1 deg, position 2 | 14.24 | mm | 0.285 | printed | TABLE-US-00011 or the text next to it |
| f_3 | focal length | position 3 | 67.9 | mm | 0.272 | printed | TABLE-US-00011 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 70.66 | mm | 0.283 | printed | TABLE-US-00011 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 11.6 deg, position 3 | 14.24 | mm | 0.285 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
