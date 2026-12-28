# Zoom lens, 12 elements, 12.247 to 117.568 mm, f/4 to 6.2

- lens: US9052496B2/example-4
- source: US9052496B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.247 to 117.568
- f_number: 4 to 6.2
- half_field_deg: 42.3 to 5.25
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS IMAGING CORP. from the patent "Zoom lens and image pickup apparatus using the
same". It has 12 elements and 10 aspheric surfaces. The focal length is 12.247 to 117.568 mm at f/4
to 6.2, with a half field of 42.3 to 5.25 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d19 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 12.247 | 4 | 42.3 | 0.5 | 28.33 | 1.806 | 4.592 |
| 2 | 34.009 | 5.5 | 17.65 | 16.51 | 12.398 | 5.015 | 15.148 |
| 3 | 117.568 | 6.2 | 5.25 | 39.263 | 1 | 9.46 | 18.516 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.252 | 1.4 | 2.00069 / 25.46 | element 1 |
| 2 | 37.307 | 6.7 | 1.497 / 81.61 | element 2 |
| 3 | 296.695 | 0.1 | air |  |
| 4 | 56.167 | 3.472 | 1.603 / 65.44 | element 3 |
| 5 | 180.333 | d5 | air |  |
| 6 | 109.46 | 1.2 | 1.883 / 40.76 | element 4 |
| 7 | 13.5 | 4.634 | air |  |
| 8 | -27.368 | 1.1 | 1.72903 / 54.04 | element 5, asphere |
| 9 | 29.555 | 1.44 | air | asphere |
| 10 | 25.732 | 2.3 | 1.94595 / 17.98 | element 6 |
| 11 | 83.935 | d11 | air |  |
| 12 | infinity | 1.3 | air | stop |
| 13 | 10.255 | 2.941 | 1.497 / 81.54 | element 7, asphere |
| 14 | 60.947 | 3.152 | air | asphere |
| 15 | 27.962 | 5.449 | 1.63854 / 55.38 | element 8 |
| 16 | -7.872 | 0.8 | 1.883 / 40.76 | element 9 |
| 17 | -592.74 | 0.3 | air |  |
| 18 | 13.368 | 2.8 | 1.51633 / 64.14 | element 10, asphere |
| 19 | -230.393 | d19 | air | asphere |
| 20 | 166.407 | 1 | 1.80139 / 45.45 | element 11, asphere |
| 21 | 11.821 | d21 | air | asphere |
| 22 | 179.705 | 4.603 | 1.4971 / 81.56 | element 12, asphere |
| 23 | -22.868 | 15.653 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | 0 | 1.728E-07 | 2.6974E-07 | 1.8914E-10 | -9.8172E-12 | 0 |
| 9 | 0 | 9.509E-06 | 2.1983E-07 | 2.2921E-09 | -2.4096E-11 | 0 |
| 13 | 0 | -1.58E-05 | 4.5E-07 | -2.3463E-08 | 1.7222E-10 | -5.4219E-12 |
| 14 | 0 | -1.8634E-06 | 1.8315E-07 | -2.8586E-08 | -7.7086E-11 | -1.9235E-12 |
| 18 | 0 | 4.136E-05 | 2.301E-06 | -6.8235E-08 | 0 | 0 |
| 19 | 0 | 2.4772E-04 | 3.6931E-06 | -8.0091E-08 | 0 | 0 |
| 20 | 0 | 1.4773E-05 | -4.5608E-07 | -1.9724E-08 | 5.8799E-10 | 0 |
| 21 | 0 | 3.0185E-05 | -3.671E-07 | -5.2205E-08 | 1.157E-09 | 0 |
| 22 | 0 | -2.2915E-05 | 1.5349E-07 | 2.2202E-09 | -1.7048E-11 | 0 |
| 23 | 0 | -2.0317E-05 | -1.9223E-07 | 5.5225E-09 | -2.6769E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.247 | mm | 0.049 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 15.653 | mm | 0.0626 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.3 deg, position 1 | 10.04 | mm | 0.201 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 34.009 | mm | 0.136 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 15.653 | mm | 0.0626 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 117.568 | mm | 0.47 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 15.653 | mm | 0.0626 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
