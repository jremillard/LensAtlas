# Zoom lens, 15 elements, 28.8 to 193.996 mm, f/3.61 to 5.8

- lens: US6556356B2/example-2
- source: US6556356B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 193.996
- f_number: 3.61 to 5.8
- half_field_deg: 38.09 to 6.18
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 15 elements and 2
aspheric surfaces. The focal length is 28.8 to 193.996 mm at f/3.61 to 5.8, with a half field of
38.09 to 6.18 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d16 | d23 | d30 |
|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 3.61 | 38.085 | 2.0274 | 21.9978 | 8.0239 | 41.680539 |
| 2 | 76.6109 | 5.04 | 15.335 | 22.0944 | 10.958 | 4.5198 | 67.059866 |
| 3 | 193.996 | 5.8 | 6.18 | 40.3311 | 2.047 | 3.292 | 80.057877 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 3 | 1.5168 / 64.2 |  |
| 2 | infinity | 3.87 | air |  |
| 3 | 104.6936 | 2 | 1.84666 / 23.78 | element 1 |
| 4 | 56.1801 | 8 | 1.603 / 65.47 | element 2 |
| 5 | 638.1309 | 0.15 | air |  |
| 6 | 53.4848 | 5.6 | 1.713 / 53.85 | element 3 |
| 7 | 182.9089 | d7 | air |  |
| 8 | 165.346 | 0.12 | 1.5202 / 52.02 | element 4, asphere |
| 9 | 92.4609 | 1 | 1.8042 / 46.51 | element 5 |
| 10 | 16.0243 | 6.9 | air |  |
| 11 | -38.4504 | 0.9 | 1.7725 / 49.61 | element 6 |
| 12 | 69.2949 | 0.2 | air |  |
| 13 | 36.1887 | 4.25 | 1.84666 / 23.78 | element 7 |
| 14 | -44.0866 | 1.3 | air |  |
| 15 | -24.7174 | 0.9 | 1.755 / 52.32 | element 8 |
| 16 | -333.4697 | d16 | air |  |
| 17 | infinity | 1 | air | stop |
| 18 | 34.0807 | 2.8 | 1.6516 / 58.54 | element 9 |
| 19 | -234.425 | 0.1 | air |  |
| 20 | 26.7167 | 4.6 | 1.497 / 81.61 | element 10 |
| 21 | -35.8958 | 0.4 | air |  |
| 22 | -30.752 | 0.9 | 1.834 / 37.17 | element 11 |
| 23 | 100 | d23 | air |  |
| 24 | 36.8654 | 4.1 | 1.56384 / 60.69 | element 12, asphere |
| 25 | -33.6307 | 2.1 | air |  |
| 26 | 40.3424 | 1.5 | 1.76182 / 26.52 | element 13 |
| 27 | 22.6704 | 3.9 | air |  |
| 28 | -1268.6439 | 5.45 | 1.59551 / 39.23 | element 14 |
| 29 | -11.9507 | 1.1 | 1.83481 / 42.72 | element 15 |
| 30 | -54.4637 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 3.6571 | 8.7915E-06 | -1.0601E-08 | 4.3226E-12 | 9.7295E-14 |
| 24 | -1.49 | -1.2005E-05 | 2.5279E-08 | 5.3759E-12 | 2.5849E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 41.6802 | mm | 0.167 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 76.6109 | mm | 0.306 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 193.996 | mm | 0.776 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
