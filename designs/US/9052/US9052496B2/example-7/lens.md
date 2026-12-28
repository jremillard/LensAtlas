# Zoom lens, 12 elements, 14.294 to 97.915 mm, f/3.9 to 6

- lens: US9052496B2/example-7
- source: US9052496B2
- example: Example 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.294 to 97.915
- f_number: 3.9 to 6
- half_field_deg: 38 to 6.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS IMAGING CORP. from the patent "Zoom lens and image pickup apparatus using the
same". It has 12 elements and 9 aspheric surfaces. The focal length is 14.294 to 97.915 mm at f/3.9
to 6, with a half field of 38 to 6.45 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 14.294 | 3.9 | 38 | 0.679 | 11.074 | 3.543 | 1.205 | 4.273 |
| 2 | 35.011 | 5.5 | 17.15 | 16.881 | 6.361 | 1 | 3.937 | 12.87 |
| 3 | 97.915 | 6 | 6.45 | 36.839 | 1 | 1 | 5.481 | 18.844 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.721 | 1.4 | 1.84666 / 23.78 | element 1 |
| 2 | 39.622 | 4.9 | 1.603 / 65.44 | element 2 |
| 3 | 193.303 | 0.1 | air |  |
| 4 | 43.537 | 3.2 | 1.59282 / 68.63 | element 3 |
| 5 | 104.731 | d5 | air |  |
| 6 | 44.895 | 1.2 | 1.883 / 40.76 | element 4 |
| 7 | 9.906 | 4.677 | air |  |
| 8 | -18.462 | 1.1 | 1.72903 / 54.04 | element 5, asphere |
| 9 | 35.951 | 0.1 | air | asphere |
| 10 | 28.542 | 1.8 | 1.94595 / 17.98 | element 6 |
| 11 | -346.262 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 9.112 | 4.696 | 1.58313 / 59.38 | element 7, asphere |
| 14 | -23.98 | 0.1 | air | asphere |
| 15 | 48.514 | 2.926 | 1.497 / 81.61 | element 8 |
| 16 | -11.614 | 0.7 | 1.90366 / 31.32 | element 9 |
| 17 | 13.996 | 2 | 1.81474 / 37.03 | element 10 |
| 18 | -34.396 | d18 | air | asphere |
| 19 | -72.173 | 0.8 | 1.53071 / 55.69 | element 11, asphere |
| 20 | 13.592 | d20 | air | asphere |
| 21 | -94.682 | 4.8 | 1.53071 / 55.69 | element 12, asphere |
| 22 | -19.005 | 16.911 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | 0 | -3.4799E-04 | 8.8145E-06 | -1.3878E-07 | 1.2747E-09 | 0 |
| 9 | 0 | -3.3105E-04 | 9.8427E-06 | -1.6282E-07 | 1.591E-09 | 0 |
| 13 | 0 | -4.5382E-05 | -8.8847E-07 | 6.3227E-09 | 1.7632E-10 | -1.311E-11 |
| 14 | 0 | 1.1624E-04 | -2.6691E-06 | 7.0485E-09 | 4.7389E-10 | -1.2123E-11 |
| 18 | 0 | 1.7182E-04 | 6.4707E-06 | -7.02E-08 | 4.1778E-09 | 0 |
| 19 | 0 | 2.5249E-04 | -8.8999E-06 | -1.6699E-07 | 8.0079E-09 | 0 |
| 20 | 0 | 3.0911E-04 | -1.2276E-05 | -1.9881E-08 | 4.6193E-09 | 0 |
| 21 | 0 | 3.0206E-05 | 9.8351E-08 | 2.0669E-09 | -2.6629E-11 | 0 |
| 22 | 0 | 3.0043E-05 | -1.5829E-07 | 5.3849E-09 | -3.42E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.294 | mm | 0.0572 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 16.911 | mm | 0.0676 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.0 deg, position 1 | 10.19 | mm | 0.204 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 35.011 | mm | 0.14 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 16.911 | mm | 0.0676 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 97.915 | mm | 0.392 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 16.911 | mm | 0.0676 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
