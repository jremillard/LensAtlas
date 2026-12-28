# Zoom lens, 8 elements, 6.8 to 44.537 mm, f/3.43 to 4.57

- lens: US8325425B2/table-11
- source: US8325425B2
- example: Table 11, TABLE-US-00011 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.8 to 44.537
- f_number: 3.43 to 4.57
- half_field_deg: 32.04 to 4.91
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 8 elements and 5 aspheric surfaces. The focal length is 6.8 to 44.537 mm at f/3.43 to 4.57,
with a half field of 32.04 to 4.91 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d7 | d13 | d15 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.7999 | 3.42679 | 32.0408 | 0.6 | 15.4165 | 2.4448 | 7.8846 | 0.509492 |
| 2 | 17.3217 | 4.00985 | 12.5843 | 10.9391 | 5.6233 | 3.4802 | 10.0448 | 0.511767 |
| 3 | 44.5372 | 4.56886 | 4.9066 | 21.3625 | 1.3 | 12.6158 | 3.1939 | 0.52008 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.01411 | 0.8 | 2.14422 / 17.5 | element 1 |
| 2 | 16.76615 | 2.5 | 1.8208 / 42.7 | element 2 |
| 3 | 101.4276 | d3 | air | asphere |
| 4 | -71.58793 | 1 | 1.85976 / 40.6 | element 3, asphere |
| 5 | 5.13092 | 1.0957 | air | asphere |
| 6 | 7.40182 | 1.7 | 2.0017 / 20.6 | element 4 |
| 7 | 14.3527 | d7 | air |  |
| 8 | infinity | 0 | air | stop |
| 9 | 4.80218 | 2.1 | 1.77377 / 47.2 | element 5, asphere |
| 10 | 9.87535 | 0.8 | 1.92286 / 20.9 | element 6 |
| 11 | 4.30138 | 0.5 | air |  |
| 12 | 11.64846 | 1.5 | 1.8042 / 46.5 | element 7 |
| 13 | -48.27259 | d13 | air |  |
| 14 | 19.51788 | 1.3 | 1.8042 / 46.5 | element 8, asphere |
| 15 | -601.2167 | d15 | air |  |
| 16 | infinity | 1 | 1.5168 / 64.2 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.96399E-06 | 8.3879E-10 | 0 | 0 |
| 4 | 0 | 2.08635E-05 | 4.82445E-07 | 0 | 0 |
| 5 | -2.72794 | 2.05037E-03 | -3.37206E-05 | 8.72404E-07 | -5.23638E-09 |
| 9 | -0.461942 | 1.03075E-04 | 2.43831E-05 | -4.51015E-06 | 4.15499E-07 |
| 14 | 0 | 2.82102E-05 | 3.05454E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.7999 | mm | 0.0272 | printed | TABLE-US-00011 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.50957 | mm | 0.006 | printed | TABLE-US-00011 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 32.0408 deg, position 1 | 3.83 | mm | 0.0766 | printed | TABLE-US-00011 or the text next to it |
| f_2 | focal length | position 2 | 17.3217 | mm | 0.0693 | printed | TABLE-US-00011 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.51183 | mm | 0.00866 | printed | TABLE-US-00011 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 12.5843 deg, position 2 | 3.83 | mm | 0.0766 | printed | TABLE-US-00011 or the text next to it |
| f_3 | focal length | position 3 | 44.5372 | mm | 0.178 | printed | TABLE-US-00011 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.52021 | mm | 0.0223 | printed | TABLE-US-00011 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.9066 deg, position 3 | 3.83 | mm | 0.0766 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
