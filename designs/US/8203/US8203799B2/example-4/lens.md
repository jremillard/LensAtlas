# Zoom lens, 8 elements, 5 to 15 mm, f/2.9 to 5.94

- lens: US8203799B2/example-4
- source: US8203799B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5 to 15
- f_number: 2.9 to 5.94
- half_field_deg: 41.1 to 14.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Lens component, image forming optical system,
and electronic image pickup apparatus using the same". It has 8 elements and 8 aspheric surfaces.
The focal length is 5 to 15 mm at f/2.9 to 5.94, with a half field of 41.1 to 14.1 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 4.99999 | 2.9 | 41.1 | 6.68883 | 0.70196 | 5.43069 |
| 2 | 8.66004 | 4.0526 | 23.8 | 2.86329 | 7.0243 | 3.57999 |
| 3 | 14.99997 | 5.9379 | 14.1 | 0.39997 | 14.1711 | 1.07174 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -10.1661 | 0.8 | 1.53071 / 55.69 | element 1, asphere |
| 2 | 8.639 | 0.7 | 1.7629 / 15.8 | element 2, asphere |
| 3 | 18.2042 | 0.8 | 1.53071 / 55.69 | element 3 |
| 4 | 9.6743 | d4 | air | asphere |
| 5 | 3.2475 | 1.2 | 1.53071 / 55.69 | element 4, asphere |
| 6 | 67.6695 | 0.15 | 1.63387 / 23.38 | element 5 |
| 7 | 3.9299 | 1.1873 | air | asphere |
| 8 | infinity | 0.6 | air | stop |
| 9 | 10.0527 | 1 | 1.7432 / 49.34 | element 6, asphere |
| 10 | -14.2047 | d10 | air |  |
| 11 | -8.5167 | 1.2 | 1.53071 / 55.69 | element 7 |
| 12 | -4.5545 | d12 | air | asphere |
| 13 | -7.2248 | 0.6 | 1.53071 / 55.69 | element 8, asphere |
| 14 | 4842.0193 | 0.3 | air |  |
| 15 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.39127 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 1.349E-03 | -1.2086E-05 | 6.4769E-08 |
| 2 | 0 | 1.5919E-05 | -5.4715E-06 | 0 |
| 4 | 0 | 1.4657E-04 | 7.1237E-05 | 1.4782E-07 |
| 5 | -2.0128 | 2.0186E-03 | -5.4178E-05 | -3.6814E-05 |
| 7 | 0 | -4.0422E-03 | 1.5411E-04 | -1.0696E-04 |
| 9 | -0.5955 | -8.007E-04 | -4.3732E-05 | 1.1379E-05 |
| 12 | -1.0857 | 7.8164E-04 | 0 | 0 |
| 13 | 0 | 5.0292E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.99999 | mm | 0.02 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.39127 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.1 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 8.66004 | mm | 0.0346 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.3903 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 23.8 deg, position 2 | 3.84 | mm | 0.0768 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 14.99997 | mm | 0.06 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.39137 | mm | 0.0075 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 14.1 deg, position 3 | 3.84 | mm | 0.0768 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
