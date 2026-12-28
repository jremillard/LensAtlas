# Zoom lens, 9 elements, 4.89 to 23.4 mm, f/3.5 to 6.97

- lens: US8587876B2/example-6
- source: US8587876B2
- example: Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.89 to 23.4
- f_number: 3.5 to 6.97
- half_field_deg: 44.04 to 9.16
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens having optical path bending member
and image pickup apparatus equipped with same". It has 9 elements and 10 aspheric surfaces. The
focal length is 4.89 to 23.4 mm at f/3.5 to 6.97, with a half field of 44.04 to 9.16 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 4.89 | 3.5 | 44.04 | 19.3 | 6.18 | 1.16 | 2.54 |
| 2 | 10.8 | 5.76 | 19.265 | 9.24 | 7.09 | 10.47 | 2.35 |
| 3 | 23.4 | 6.97 | 9.165 | 0.71 | 14.92 | 13.24 | 0.4 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -8.064 | 0.97 | 1.5311 / 55.91 | element 1, asphere |
| 2 | 7.911 | 2.31 | air | asphere |
| 3 | infinity | 7 | 1.883 / 40.8 |  |
| 4 | infinity | 0.3 | air |  |
| 5 | 38.761 | 1.42 | 1.63493 / 23.9 | element 2, asphere |
| 6 | -17.817 | 0.1 | air | asphere |
| 7 | 115.199 | 0.5 | 1.738 / 32.26 | element 3 |
| 8 | 19.007 | d8 | air |  |
| 9 | infinity | 0.7 | air | stop |
| 10 | 7.442 | 3.5 | 1.497 / 81.54 | element 4, asphere |
| 11 | -16.608 | 0.1 | air | asphere |
| 12 | 12.189 | 2.25 | 1.5588 / 62.55 | element 5 |
| 13 | -38.244 | 0.5 | 1.72825 / 28.46 | element 6 |
| 14 | 10.486 | d14 | air |  |
| 15 | -7.127 | 0.5 | 1.48749 / 70.23 | element 7 |
| 16 | 117.173 | d16 | air | asphere |
| 17 | -12.335 | 0.96 | 1.5311 / 55.91 | element 8 |
| 18 | -6.212 | d18 | air | asphere |
| 19 | 22.356 | 2.69 | 1.5311 / 55.91 | element 9, asphere |
| 20 | -15.107 | 0.35 | air | asphere |
| 21 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.5 | air |  |
| 23 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 24 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.92254E-03 | -3.05452E-05 | 2.95162E-07 | -1.96811E-10 |
| 2 | 0 | 3.00358E-04 | 5.85037E-05 | -2.09886E-06 | 1.94417E-08 |
| 5 | 0 | -7.55038E-04 | 6.27574E-06 | 0 | 0 |
| 6 | 0 | -5.69667E-04 | 7.47124E-07 | 0 | 0 |
| 10 | 0 | -1.1664E-04 | -5.81051E-06 | 8.88556E-07 | 6.10606E-09 |
| 11 | 0 | 3.62002E-04 | -1.98208E-06 | 6.94737E-07 | 3.69823E-08 |
| 16 | 0 | 7.91854E-04 | -1.78713E-05 | 1.3793E-06 | 0 |
| 18 | 0 | 1.3515E-03 | 5.19416E-05 | -1.13501E-06 | 0 |
| 19 | 0 | -1.99872E-04 | 8.28693E-06 | 0 | 0 |
| 20 | 0 | -2.69595E-03 | 7.85161E-05 | -5.57333E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.89 | mm | 0.0196 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 44.04 deg, position 1 | 3.94 | mm | 0.0788 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 10.8 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 19.265 deg, position 2 | 3.94 | mm | 0.0788 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 23.4 | mm | 0.0936 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 9.165 deg, position 3 | 3.94 | mm | 0.0788 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
