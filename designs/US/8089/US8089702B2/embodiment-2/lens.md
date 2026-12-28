# Zoom lens, 11 elements, 6.203 to 23.066 mm, f/3.65 to 4.66

- lens: US8089702B2/embodiment-2
- source: US8089702B2
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.203 to 23.066
- f_number: 3.65 to 4.66
- half_field_deg: 33.21 to 9.23
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and image pickup apparatus". It has 11
elements and 7 aspheric surfaces. The focal length is 6.203 to 23.066 mm at f/3.65 to 4.66, with a
half field of 33.21 to 9.23 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d13 | d17 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 6.203 | 3.65 | 33.207 | 0.4 | 6.856 | 7.74 | 0.9 |
| 2 | 10.662 | 3.81 | 19.556 | 3.788 | 3.468 | 4.905 | 3.735 |
| 3 | 23.066 | 4.66 | 9.229 | 6.856 | 0.4 | 0.695 | 7.945 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.704 | 0.75 | 1.92286 / 20.9 | element 1 |
| 2 | 11.511 | 1.55 | air |  |
| 3 | infinity | 8.1 | 1.90366 / 42.984 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 10.71 | 2.069 | 1.6935 / 53.2 | element 2, asphere |
| 6 | -24.153 | d6 | air | asphere |
| 7 | -62.064 | 0.6 | 1.85135 / 40.1 | element 3, asphere |
| 8 | 5.432 | 0.785 | air | asphere |
| 9 | -51.275 | 0.43 | 1.7859 / 43.9 | element 4 |
| 10 | 6.968 | 1.442 | 1.84666 / 23.8 | element 5 |
| 11 | -18.701 | 0.378 | air |  |
| 12 | -6.924 | 0.43 | 1.80611 / 40.7 | element 6 |
| 13 | -26.916 | d13 | air |  |
| 14 | 12.892 | 1.362 | 1.58313 / 59.5 | element 7, asphere |
| 15 | -13.293 | 0.2 | air | asphere |
| 16 | infinity | 1.5 | air | stop |
| 17 | infinity | d17 | air |  |
| 18 | 13.635 | 2.813 | 1.58313 / 59.5 | element 8, asphere |
| 19 | -5.606 | 0.43 | 1.8061 / 33.3 | element 9 |
| 20 | -10.748 | d20 | air |  |
| 21 | 18.029 | 0.43 | 2.00069 / 25.5 | element 10 |
| 22 | 6.346 | 1.703 | air |  |
| 23 | 10.128 | 2.007 | 1.48749 / 70.4 | element 11 |
| 24 | -47.032 | 6.625 | air |  |
| 25 | infinity | 0.8 | 1.5168 / 64.2 |  |
| 26 | infinity | 3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -0.079 | -1.14E-04 | 5.552E-08 | 1.744E-08 | -1.434E-09 |
| 6 | 0.007 | 1.018E-05 | 1.301E-06 | -2.337E-08 | -6.632E-10 |
| 7 | 0 | 7.799E-05 | 3.076E-06 | 1.623E-07 | 3.792E-10 |
| 8 | 0 | -6.641E-04 | 7.335E-06 | -2.056E-06 | 2.145E-07 |
| 14 | 0 | -1.46E-04 | 1.482E-05 | 4.687E-07 | 3.397E-08 |
| 15 | 0 | 2.005E-04 | 8.456E-06 | 1.12E-06 | 9.509E-09 |
| 18 | 0 | -1.001E-04 | 4.09E-06 | -8.39E-08 | 6.934E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.203 | mm | 0.0248 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 10.662 | mm | 0.0426 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 23.066 | mm | 0.0923 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, stop.
