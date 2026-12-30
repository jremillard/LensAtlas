# Zoom lens, 8 elements, 6.5 to 18.54 mm, f/3.18 to 5.66

- lens: US7477456B2/example-3
- source: US7477456B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.5 to 18.54
- f_number: 3.18 to 5.66
- half_field_deg: 31 to 11.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Zoom lens". It has 8 elements and 8
aspheric surfaces. The focal length is 6.5 to 18.54 mm at f/3.18 to 5.66, with a half field of 31 to
11.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: behind surface 6, at the distance s6 in the table, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | s6 | d13 | d15 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.5 | 3.18 | 31 | 13.87 | 13.37 | 6.72 | 1.97 | 0.38994 |
| 2 | 11 | not given | not given | 6.6 | 6.1 | 11.68 | 2.07 | 0.36928 |
| 3 | 18.54 | 5.66 | 11.1 | 2.11 | 1.61 | 20.17 | 2.64 | 0.31912 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -117.3254 | 0.8 | 1.525 / 56.0 | element 1 |
| 2 | 4.754831 | 0.81 | air | asphere |
| 3 | 6.039854 | 0.98 | 1.525 / 56.0 | element 2 |
| 4 | 5.23953 | 1.09 | air | asphere |
| 5 | 7.833425 | 1.47 | 1.607 / 27.1 | element 3, asphere |
| 6 | 20.44105 | d6 | air | asphere |
| 7 | 9.693716 | 1.2 | 1.883 / 40.8 | element 4 |
| 8 | 210.6929 | 0.2 | air |  |
| 9 | 5.359257 | 1.5 | 1.730 / 54.7 | element 5 |
| 10 | 30.40548 | 0.9 | 1.847 / 23.8 | element 6 |
| 11 | 4.156421 | 1 | air |  |
| 12 | -17.35794 | 0.9 | 1.525 / 56.0 | element 7, asphere |
| 13 | -14.34706 | d13 | air | asphere |
| 14 | 19.59119 | 1.7 | 1.525 / 56.0 | element 8, asphere |
| 15 | -12.83547 | d15 | air | asphere |
| 16 | infinity | 0.39 | 1.548 / 66.7 | prism, filter or cover glass |
| 17 | infinity | 0.67 | air |  |
| 18 | infinity | 0.5 | 1.516 / 64.1 | prism, filter or cover glass |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.8997 | 6.6468E-04 | 1.9894E-05 | 7.4559E-07 | 1.8635E-08 | -3.3158E-09 | 0 |
| 4 | 0 | -2.5108E-04 | -4.3875E-05 | -1.3435E-06 | -4.3985E-09 | 1.421E-09 | 6.8846E-11 |
| 5 | 0 | -4.6698E-05 | -1.9243E-05 | -1.3691E-06 | -4.7759E-08 | -2.4043E-09 | 0 |
| 6 | 0 | -2.6621E-04 | -1.0389E-05 | -6.0923E-07 | -1.5691E-07 | 3.1382E-09 | 0 |
| 12 | 0 | -3.7038E-04 | 8.1334E-05 | 1.0256E-05 | -2.065E-06 | 0 | 0 |
| 13 | 0 | 8.3584E-04 | 6.8145E-05 | 2.3787E-05 | -2.6671E-06 | 0 | 0 |
| 14 | 0 | -6.1976E-04 | 3.4854E-05 | -2.8653E-06 | 9.9452E-08 | 0 | 0 |
| 15 | 0 | -4.9994E-04 | 4.8978E-05 | -3.5923E-06 | 1.1579E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.5 | mm | 0.026 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 11 | mm | 0.044 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 18.54 | mm | 0.0742 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- F-number (3.18 to 5.66) and full field (62.0 to 22.2 degrees) are printed only for the two ends of
  the zoom range.
- The table puts the stop 0.50 mm forward from the 5th surface, the same words as in the other
  examples. There this is the first surface of the second lens group, which contains the stop. Here
  that group begins with surface 7, and only from there do the rays of the field meet (at 15.5
  degrees within 6 micrometers, else more than 100). So the stop is set 0.5 mm in front of surface
  7.
