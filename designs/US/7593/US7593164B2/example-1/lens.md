# Zoom lens, 12 elements, 5.045 to 58.728 mm, f/2.85 to 3.68

- lens: US7593164B2/example-1
- source: US7593164B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.045 to 58.728
- f_number: 2.85 to 3.68
- half_field_deg: 38.68 to 3.71
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Zoom lens system and image-sensing
apparatus having image shake correcting capability". It has 12 elements and 4 aspheric surfaces. The
focal length is 5.045 to 58.728 mm at f/2.85 to 3.68, with a half field of 38.68 to 3.71 degrees.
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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d20 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.045 | 2.85 | 38.683 | 0.5 | 24.0588 | 2 | 3.1204 | 1.201183 |
| 2 | 17.457 | 3.624 | 12.237 | 13.996 | 8.9834 | 4.2191 | 5.4992 | 1.202121 |
| 3 | 58.728 | 3.678 | 3.713 | 25.3371 | 0.7873 | 3.9155 | 6.1972 | 1.202908 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.134 | 1.5 | 1.84666 / 23.78 | element 1 |
| 2 | 27.178 | 5.4 | 1.48749 / 70.45 | element 2 |
| 3 | 395.693 | 0.1 | air |  |
| 4 | 27.076 | 3.6 | 1.7725 / 49.65 | element 3 |
| 5 | 87.156 | d5 | air |  |
| 6 | 63.747 | 0.9 | 1.883 / 40.8 | element 4 |
| 7 | 9.313 | 4.3 | air |  |
| 8 | -30.028 | 0.7 | 1.72916 / 54.66 | element 5 |
| 9 | 10.717 | 1.28 | air |  |
| 10 | 13.037 | 2.4 | 1.92286 / 20.88 | element 6 |
| 11 | 41.109 | d11 | air |  |
| 12 | 38.386 | 1.6 | 1.8042 / 46.49 | element 7 |
| 13 | -33.376 | 0.25 | air |  |
| 14 | infinity | 0.87 | air | stop |
| 15 | 10.497 | 2.6 | 1.59551 / 39.23 | element 8 |
| 16 | -8.918 | 2 | 1.8061 / 33.27 | element 9 |
| 17 | 5.46 | 3.9 | 1.65844 / 50.84 | element 10 |
| 18 | -11.89 | d18 | air |  |
| 19 | 8.445 | 1.4 | 1.607 / 27.1 | element 11, asphere |
| 20 | 3.591 | d20 | air | asphere |
| 21 | 16.747 | 3.7 | 1.53048 / 55.72 | element 12, asphere |
| 22 | -13.01 | 2.488 | air | asphere |
| 23 | infinity | 1.1 | 1.5168 / 64.2 |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 19 | 0 | -2.8022E-03 | 1.2536E-04 | -5.1902E-06 | 8.6442E-08 |
| 20 | 0 | -4.9351E-03 | 1.0523E-04 | -1.3011E-05 | -6.0193E-07 |
| 21 | 0 | 8.334E-04 | 3.9663E-05 | -1.4564E-06 | 2.988E-08 |
| 22 | 0 | 8.3422E-04 | 2.926E-05 | -5.7893E-07 | 2.9784E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.045 | mm | 0.0202 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.2 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.683 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 17.457 | mm | 0.0698 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.2 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 58.728 | mm | 0.235 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.2002 | mm | 0.0294 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
