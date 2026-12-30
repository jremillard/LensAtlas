# Zoom lens, 8 elements, 38.9 to 131 mm, f/6.53 to 15.14

- lens: US6327100B1/example-3
- source: US6327100B1
- example: Example 3, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.9 to 131
- f_number: 6.53 to 15.14
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 8 elements and 5
aspheric surfaces. The focal length is 38.9 to 131 mm at f/6.53 to 15.14. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d16 |
|---|---|---|---|---|---|---|
| 1 | 38.9 | 6.53 | not given | 2 | 8.77488 | 7.560166 |
| 2 | 68 | 9.51 | not given | 5.8433 | 4.47604 | 23.193246 |
| 3 | 131 | 15.14 | not given | 9.05851 | 0.95 | 55.880476 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.7618 | 2 | 1.48749 / 70.23 | element 1, asphere |
| 2 | -47.7516 | 0.1 | air |  |
| 3 | -50.0335 | 1 | 1.8044 / 39.59 | element 2 |
| 4 | 65.7939 | d4 | air |  |
| 5 | -20.6074 | 1.1384 | 1.788 / 47.37 | element 3, asphere |
| 6 | -61.5927 | 0.9345 | air |  |
| 7 | infinity | 0.6 | air | stop |
| 8 | 17.5315 | 1.0261 | 1.7859 / 44.2 | element 4 |
| 9 | 7.2494 | 3.5035 | 1.57099 / 50.8 | element 5 |
| 10 | -16.5811 | d10 | air | asphere |
| 11 | -7.7031 | 0.75 | 1.7725 / 49.6 | element 6, asphere |
| 12 | -45.3636 | 0 | air |  |
| 13 | -45.3636 | 3.88 | 1.72825 / 28.46 | element 7 |
| 14 | -13.319 | 0.45 | air |  |
| 15 | -11.4317 | 1.5 | 1.7725 / 49.6 | element 8, asphere |
| 16 | -27.9273 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -4.487E-06 | -2.0397E-07 | 8.3341E-09 | -1.1247E-10 |
| 5 | 0 | -2.0608E-05 | -5.5658E-07 | 1.098E-08 | -1.4641E-10 |
| 10 | 0 | 4.3243E-05 | -3.0233E-07 | -1.8616E-07 | 5.7028E-10 |
| 11 | 0 | 1.5118E-04 | -2.1174E-06 | 1.2755E-07 | -1.5496E-09 |
| 15 | 0 | 3.2692E-05 | 8.1875E-07 | -7.7102E-09 | 1.0063E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.9 | mm | 0.156 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 68 | mm | 0.272 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 131 | mm | 0.524 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.56 | mm | 0.0302 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 23.19 | mm | 0.0928 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 55.88 | mm | 0.224 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: surface 5, A4. The table of this example prints -2.0608E-06. The patent prints
  the same digits in another place as -2.0608E-05. With that the blur on the axis is about 10 times
  smaller, and over the field 1.2 times.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints 3.19 for the second image distance and 8.0 for the second focal length in the
  heading. The first digits are missing: the table of the spaces has 68.0.
