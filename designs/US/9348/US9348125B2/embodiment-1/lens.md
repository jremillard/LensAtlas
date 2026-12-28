# Zoom lens, 13 elements, 1 to 2.637 mm, f/2.91

- lens: US9348125B2/embodiment-1
- source: US9348125B2
- example: Embodiment 1, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2.637
- f_number: 2.91
- half_field_deg: 43.95 to 17.78
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Zoom lens
system, interchangeable lens apparatus and camera system". It has 13 elements and 6 aspheric
surfaces. The focal length is 1 to 2.637 mm at f/2.91, with a half field of 43.95 to 17.78 degrees.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d11 | d13 | d16 | d21 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1.0001 | 2.91284 | 43.9473 | 2.0578 | 0.1054 | 0.1197 | 0.3198 | 0.1818 | 0.3196 | 0.5137 |
| 2 | 1.6243 | 2.9195 | 28.0651 | 0.8132 | 0.1931 | 0.1595 | 0.1924 | 0.1143 | 0.3602 | 0.942 |
| 3 | 2.6368 | 2.91362 | 17.7759 | 0.04 | 0.3855 | 0.1194 | 0.04 | 0.1317 | 0.7978 | 1.0885 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.3323 | 0.1002 | 1.713 / 53.9 | element 1 |
| 2 | 1.1822 | 0.4521 | air |  |
| 3 | 13.9586 | 0.0801 | 1.5176 / 63.5 | element 2, asphere |
| 4 | 3.3613 | 0.0582 | air | asphere |
| 5 | 3.9448 | 0.1482 | 1.84666 / 23.8 | element 3 |
| 6 | 15.9251 | d6 | air |  |
| 7 | 2.2361 | 0.1502 | 1.8042 / 46.5 | element 4 |
| 8 | 46.6324 | 0.008 | air |  |
| 9 | 1.3571 | 0.0481 | 1.68893 / 31.2 | element 5 |
| 10 | 0.8454 | 0.4149 | 1.59282 / 68.6 | element 6 |
| 11 | -5.6178 | d11 | air |  |
| 12 | -3.2166 | 0.0401 | 1.71736 / 29.5 | element 7 |
| 13 | -141.5039 | d13 | air |  |
| 14 | infinity | 0.0801 | air | stop |
| 15 | -7.4149 | 0.0401 | 1.5176 / 63.5 | element 8, asphere |
| 16 | 2.0317 | d16 | air |  |
| 17 | 1.1269 | 0.0321 | 1.80518 / 25.5 | element 9 |
| 18 | 0.8168 | 0.2167 | 1.59282 / 68.6 | element 10 |
| 19 | -3.2497 | 0.008 | air |  |
| 20 | 2.4404 | 0.0401 | 1.5176 / 63.5 | element 11, asphere |
| 21 | 2.9672 | d21 | air |  |
| 22 | -8.9603 | 0.0401 | 1.80998 / 40.9 | element 12, asphere |
| 23 | 1.2281 | d23 | air | asphere |
| 24 | 2.6839 | 0.1364 | 1.84666 / 23.8 | element 13 |
| 25 | 232.1024 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -1.60561E-01 | 2.87001E-01 | -1.77633E-01 | 1.96458E-02 |
| 4 | 0 | -1.81024E-01 | 2.84476E-01 | -1.95221E-01 | 1.22455E-02 |
| 15 | 0 | 4.46272E-02 | -5.19709E-02 | 0 | 0 |
| 20 | 0 | -4.45688E-01 | 5.331E-01 | -3.87056E+00 | 8.72362E+00 |
| 22 | 0 | -3.72704E-01 | 6.74732E-02 | 0 | 0 |
| 23 | 0 | -4.00437E-01 | 2.49915E-01 | 2.89334E-01 | -7.26838E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.0001 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.9473 deg, position 1 | 0.867 | mm | 0.0173 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 1.6243 | mm | 0.0065 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 2.6368 | mm | 0.0105 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
