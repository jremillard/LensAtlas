# Zoom lens, 16 elements, 4.43 to 346.505 mm, f/2.88 to 6.48

- lens: US10816781B2/table-2
- source: US10816781B2
- example: Table 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.43 to 346.505
- f_number: 2.88 to 6.48
- half_field_deg: 43.21 to 0.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by NIKON CORPORATION from the patent "Zoom lens, optical apparatus and method for
manufacturing the zoom lens". It has 16 elements and 3 aspheric surfaces. The focal length is 4.43
to 346.505 mm at f/2.88 to 6.48, with a half field of 43.21 to 0.65 degrees. The table gives 3
positions.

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

| position | focal length | F-number | half field (deg) | d7 | d15 | d23 | d26 | d29 | d31 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.43 | 2.87575 | 43.2096 | 0.75 | 60.13384 | 3.49384 | 8.5 | 4.75515 | 1.300162 |
| 2 | 39.218 | 4.65096 | 5.7207 | 64.61154 | 18.41985 | 17.8741 | 13.25234 | 2.00614 | 1.300483 |
| 3 | 346.505 | 6.47791 | 0.6537 | 96.27731 | 1.80999 | 20.68068 | 24.96239 | 0.4 | 1.299725 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 484.4033 | 2.3 | 1.7859 / 44.1699 | element 1 |
| 2 | 85 | 7.3809 | 1.437001 / 95.1004 | element 2 |
| 3 | -350.5228 | 0.1 | air |  |
| 4 | 86.0152 | 6.2 | 1.49782 / 82.5713 | element 3 |
| 5 | 6404.7076 | 0.1 | air |  |
| 6 | 94.9006 | 5 | 1.49782 / 82.5713 | element 4 |
| 7 | 317.0879 | d7 | air |  |
| 8 | 285.0282 | 1 | 1.83481 / 42.7334 | element 5 |
| 9 | 13.414 | 6.1209 | air |  |
| 10 | -28.9721 | 0.8 | 1.83481 / 42.7334 | element 6 |
| 11 | 65.6936 | 0.5807 | air |  |
| 12 | 26.2967 | 2.8915 | 1.92286 / 20.8804 | element 7 |
| 13 | -49.9285 | 0.91 | air |  |
| 14 | -23.5354 | 0.7 | 1.6968 / 55.5204 | element 8 |
| 15 | 67.7824 | d15 | air |  |
| 16 | infinity | 0.75 | air | stop |
| 17 | 12.7205 | 3 | 1.553319 / 71.6846 | element 9, asphere |
| 18 | -64.8335 | 2.65 | air | asphere |
| 19 | 27.1737 | 1 | 1.903658 / 31.315 | element 10 |
| 20 | 13.1901 | 3 | air |  |
| 21 | 18.1149 | 0.5 | 1.7859 / 44.1699 | element 11 |
| 22 | 11.11 | 3.5 | 1.49782 / 82.5713 | element 12 |
| 23 | -30.9288 | d23 | air |  |
| 24 | 81.6464 | 2.3146 | 1.53172 / 48.7796 | element 13 |
| 25 | -53.0701 | 0.5 | 1.49782 / 82.5713 | element 14 |
| 26 | 17.0991 | d26 | air |  |
| 27 | 23.85 | 1.9271 | 1.58913 / 61.15 | element 15, asphere |
| 28 | -24.7549 | 0.5 | 1.71736 / 29.5729 | element 16 |
| 29 | -65 | d29 | air |  |
| 30 | infinity | 0.71 | 1.5168 / 63.8807 |  |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 17 | 0 | -2.3567E-05 | -8.3836E-07 | 2.3372E-08 | 0 |
| 18 | 0 | 5.9006E-05 | -9.6651E-07 | 3.288E-08 | -7.9949E-11 |
| 27 | 0 | -5.644E-05 | -8.8494E-07 | 1.2292E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.43 | mm | 0.0177 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.3 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 39.218 | mm | 0.157 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.3 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 346.505 | mm | 1.39 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.3 | mm | 0.173 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
