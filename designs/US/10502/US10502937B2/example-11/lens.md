# Zoom lens, 13 elements, 3.715 to 52.569 mm, f/1.63 to 4.61

- lens: US10502937B2/example-11
- source: US10502937B2
- example: Example 11, TABLE-US-00022 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.715 to 52.569
- f_number: 1.63 to 4.61
- half_field_deg: 49.05 to 4.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Variable magnification optical system and image
pickup apparatus using the same". It has 13 elements and 8 aspheric surfaces. The focal length is
3.715 to 52.569 mm at f/1.63 to 4.61, with a half field of 49.05 to 4.15 degrees. The table gives 3
positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d17 | d19 | d26 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 3.715 | 1.632 | 49.05 | 0.672 | 40.716 | 23.62 | 1.797 | 3.485 | 3.499327 |
| 2 | 12.998 | 2.832 | 16.35 | 22.587 | 18.801 | 8.272 | 6.383 | 14.247 | 3.500319 |
| 3 | 52.569 | 4.61 | 4.15 | 40.09 | 1.298 | 1.292 | 21.614 | 5.996 | 3.501679 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 243.515 | 1.4 | 1.8 / 29.84 | element 1 |
| 2 | 36.227 | 9.104 | 1.497 / 81.54 | element 2 |
| 3 | -3770.163 | 0.142 | air |  |
| 4 | 47.688 | 5.65 | 1.883 / 40.76 | element 3 |
| 5 | 1065.342 | d5 | air |  |
| 6 | -798.882 | 0.8 | 1.755 / 52.32 | element 4 |
| 7 | 11.407 | 6.272 | air |  |
| 8 | -64.584 | 0.8 | 1.85135 / 40.1 | element 5, asphere |
| 9 | 12.632 | 2.34 | air | asphere |
| 10 | 30.643 | 3.45 | 2.00069 / 25.46 | element 6 |
| 11 | -65.636 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 17.875 | 4.132 | 1.8061 / 40.88 | element 7, asphere |
| 14 | 1079.792 | 4.587 | air | asphere |
| 15 | 21.261 | 0.553 | 1.85478 / 24.8 | element 8 |
| 16 | 9.165 | 5.65 | 1.497 / 81.54 | element 9 |
| 17 | -39.954 | d17 | air |  |
| 18 | -33.009 | 1.366 | 1.51633 / 64.14 | element 10, asphere |
| 19 | 10.2 | d19 | air | asphere |
| 20 | 11.74 | 5 | 1.59201 / 67.02 | element 11, asphere |
| 21 | -30.538 | 0.7 | air | asphere |
| 22 | 56.202 | 0.55 | 1.91082 / 35.25 | element 12 |
| 23 | 8.6 | 6.306 | 1.59282 / 68.63 | element 13 |
| 24 | -17 | 1.344 | air |  |
| 25 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | 0 | 2.1333E-04 | -5.7273E-06 | 6.8151E-08 | -4.1628E-10 | 1.0339E-12 |
| 9 | 0 | 4.2826E-05 | -6.4395E-06 | 8.3493E-08 | -5.5514E-10 | 1.4091E-12 |
| 13 | 0 | -1.2498E-05 | 7.7352E-08 | -1.3419E-09 | 3.7183E-12 | -2.2084E-13 |
| 14 | 0 | 1.4861E-05 | 8.5805E-08 | -5.6752E-10 | -3.7301E-11 | 5.0346E-14 |
| 18 | 0 | 3.8722E-04 | -1.0711E-05 | 1.4156E-07 | -5.8957E-10 | -2.5601E-12 |
| 19 | 0 | 3.6419E-04 | -1.1035E-05 | 5.7766E-08 | 1.8271E-09 | -2.4222E-11 |
| 20 | 0 | -9.5913E-06 | -3.2339E-07 | -6.0866E-08 | 1.59E-09 | -2.2086E-11 |
| 21 | 0 | 2.3047E-04 | -4.4458E-06 | 7.4719E-08 | -1.5001E-09 | 5.2578E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.715 | mm | 0.0149 | printed | TABLE-US-00022 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.173 | mm | 0.0207 | printed | TABLE-US-00022 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 49.05 deg, position 1 | 4 | mm | 0.08 | printed | TABLE-US-00022 or the text next to it |
| f_2 | focal length | position 2 | 12.998 | mm | 0.052 | printed | TABLE-US-00022 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.173 | mm | 0.0207 | printed | TABLE-US-00022 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 16.35 deg, position 2 | 4 | mm | 0.08 | printed | TABLE-US-00022 or the text next to it |
| f_3 | focal length | position 3 | 52.569 | mm | 0.21 | printed | TABLE-US-00022 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.173 | mm | 0.0263 | printed | TABLE-US-00022 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.15 deg, position 3 | 4 | mm | 0.08 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height, aspheric terms.
