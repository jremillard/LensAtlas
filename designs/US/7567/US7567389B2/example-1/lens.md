# Zoom lens, 9 elements, 3.752 to 18.011 mm, f/3.5 to 6

- lens: US7567389B2/example-1
- source: US7567389B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.752 to 18.011
- f_number: 3.5 to 6
- half_field_deg: 38.64 to 8.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Zoom lens, image pickup apparatus and
digital equipment". It has 9 elements and 9 aspheric surfaces. The focal length is 3.752 to 18.011
mm at f/3.5 to 6, with a half field of 38.64 to 8.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d6 | d9 | d15 | d17 | d21 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 3.752 | 3.5 | 38.638 | 6.6334 | 0.5086 | 7.2334 | 2.7906 | 1.4841 | 0.498011 |
| 2 | 8.255 | 4.704 | 18.454 | 3.7479 | 3.3941 | 4.3479 | 1.1873 | 5.9728 | 0.495927 |
| 3 | 18.011 | 6 | 8.797 | 0.4 | 6.742 | 1 | 0.824 | 9.684 | 0.492077 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.386 | 0.7 | 1.82114 / 24.06 | element 1 |
| 2 | 6.555 | 2.7 | air | asphere |
| 3 | infinity | 8.15 | 1.90366 / 31.31 |  |
| 4 | infinity | d4 | air |  |
| 5 | 9.374 | 1.7 | 1.58913 / 61.24 | element 2, asphere |
| 6 | -12.944 | d6 | air |  |
| 7 | -9.859 | 0.4 | 1.72916 / 54.66 | element 3 |
| 8 | 3.8 | 1.3 | 1.84666 / 23.78 | element 4 |
| 9 | 9.14 | d9 | air |  |
| 10 | infinity | 0.5 | air | stop |
| 11 | 4.582 | 1.55 | 1.58913 / 61.24 | element 5, asphere |
| 12 | -13.464 | 0.35 | air | asphere |
| 13 | 6.918 | 1.45 | 1.58913 / 61.24 | element 6 |
| 14 | -5.641 | 0.6 | 1.82114 / 24.06 | element 7 |
| 15 | 7.544 | d15 | air | asphere |
| 16 | 17.848 | 0.7 | 1.53048 / 55.72 | element 8, asphere |
| 17 | 4.02 | d17 | air | asphere |
| 18 | -232.064 | 1.75 | 1.607 / 27.1 | element 9, asphere |
| 19 | -6.097 | 0.5 | air | asphere |
| 20 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -1.9011E-04 | -7.6103E-06 | 1.9315E-07 | -6.9551E-09 |
| 5 | 0 | -2.6723E-04 | -1.3958E-05 | 1.8905E-06 | -1.0276E-07 |
| 11 | 0 | -4.3502E-05 | 7.5504E-05 | -2.527E-05 | 1.6564E-06 |
| 12 | 0 | 5.9535E-04 | 3.759E-05 | -2.2362E-05 | 1.9588E-06 |
| 15 | 0 | 3.0614E-03 | 2.1265E-04 | 1.3114E-04 | -2.1513E-05 |
| 16 | 0 | 1.7083E-03 | -1.1072E-03 | 5.2021E-04 | -6.7801E-05 |
| 17 | 0 | 1.9406E-03 | -1.4727E-03 | 6.1027E-04 | -7.6403E-05 |
| 18 | 0 | -4.2793E-03 | 1.1447E-03 | -8.2678E-05 | 1.8664E-06 |
| 19 | 0 | -6.7192E-03 | 2.0584E-03 | -1.5526E-04 | 3.6586E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.752 | mm | 0.015 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.638 deg, position 1 | 2.848 | mm | 0.057 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 8.255 | mm | 0.033 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 18.454 deg, position 2 | 2.848 | mm | 0.057 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 18.011 | mm | 0.072 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 8.797 deg, position 3 | 2.848 | mm | 0.057 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
