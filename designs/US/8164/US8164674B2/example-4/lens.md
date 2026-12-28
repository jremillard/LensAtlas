# Zoom lens, 9 elements, 5.042 to 48.615 mm, f/2.87 to 6

- lens: US8164674B2/example-4
- source: US8164674B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.042 to 48.615
- f_number: 2.87 to 6
- half_field_deg: 40.35 to 4.43
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image forming optical system and electronic
image pickup apparatus equipped with same". It has 9 elements and 9 aspheric surfaces. The focal
length is 5.042 to 48.615 mm at f/2.87 to 6, with a half field of 40.35 to 4.43 degrees. The table
gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d8 | d14 | d16 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.04198 | 2.86665 | 40.35 | 0.3 | 13.26587 | 2.06373 | 3.98036 | 0.38329 |
| 2 | 15.62788 | 4.8262 | 13.395 | 7.62161 | 6.63986 | 12.64827 | 2.02562 | 0.4051 |
| 3 | 48.61538 | 6 | 4.43 | 16.97403 | 0.9997 | 17.92436 | 1.94496 | 0.42115 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.4995 | 3.8549 | 1.7432 / 49.34 | element 1 |
| 2 | -24.0415 | 0.102 | 1.63408 / 23.39 | element 2, asphere |
| 3 | -184.2664 | d3 | air | asphere |
| 4 | 408.0248 | 0.8 | 1.85135 / 40.1 | element 3, asphere |
| 5 | 6.2345 | 2.8693 | air | asphere |
| 6 | -226.7782 | 1.368 | 1.94595 / 17.98 | element 4 |
| 7 | -13.9046 | 0.7 | 1.7432 / 49.34 | element 5 |
| 8 | 48.7621 | d8 | air | asphere |
| 9 | infinity | 0 | air | stop |
| 10 | 5.257 | 4.1685 | 1.59201 / 67.02 | element 6, asphere |
| 11 | -31.3921 | 0.101 | air | asphere |
| 12 | 5.7722 | 1.2811 | 1.497 / 81.54 | element 7 |
| 13 | -8.9679 | 0.5457 | 1.62004 / 36.26 | element 8 |
| 14 | 3.7552 | d14 | air |  |
| 15 | 22.6097 | 2.5873 | 1.52542 / 55.78 | element 9, asphere |
| 16 | -14.3688 | d16 | air | asphere |
| 17 | infinity | 0.4 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 2.4255E-05 | -1.6024E-07 | 1.0292E-08 | 0 |
| 3 | 0 | 6.5739E-06 | 6.4429E-08 | -2.5473E-09 | 0 |
| 4 | 0 | -4.7468E-05 | -7.0879E-06 | 1.8324E-07 | -1.3494E-09 |
| 5 | 0 | 2.3209E-04 | -5.5503E-06 | -2.6484E-07 | 0 |
| 8 | 0 | -4.6306E-04 | -3.6484E-06 | 1.3207E-07 | 0 |
| 10 | 0 | -2.4582E-04 | -4.7771E-06 | 1.1377E-06 | 0 |
| 11 | 0 | 1.1581E-03 | 5.9424E-06 | 5.6155E-06 | 0 |
| 15 | 2.2323 | 1.1897E-04 | -1.305E-06 | -6.0952E-08 | 0 |
| 16 | -1.4366 | 4.9634E-04 | -3.0197E-05 | 4.7407E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.04198 | mm | 0.0202 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.45719 | mm | 0.0218 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.35 deg, position 1 | 3.83 | mm | 0.0766 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 15.62788 | mm | 0.0625 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 3.52427 | mm | 0.0141 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 13.395 deg, position 2 | 3.83 | mm | 0.0766 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 48.61538 | mm | 0.194 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 3.45964 | mm | 0.0243 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.43 deg, position 3 | 3.83 | mm | 0.0766 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
