# Zoom lens, 9 elements, 5.042 to 48.609 mm, f/2.91 to 6

- lens: US8164674B2/example-1
- source: US8164674B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.042 to 48.609
- f_number: 2.91 to 6
- half_field_deg: 40.35 to 4.43
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image forming optical system and electronic
image pickup apparatus equipped with same". It has 9 elements and 8 aspheric surfaces. The focal
length is 5.042 to 48.609 mm at f/2.91 to 6, with a half field of 40.35 to 4.43 degrees. The table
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
| 1 | 5.04205 | 2.9149 | 40.35 | 0.3 | 13.56406 | 2.15124 | 3.41026 | 0.38637 |
| 2 | 15.62612 | 5.05867 | 13.46 | 7.89933 | 6.42475 | 12.52076 | 1.38767 | 0.41478 |
| 3 | 48.6093 | 6 | 4.43 | 19.56758 | 0.20022 | 16.64146 | 2.55974 | 0.4293 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.7462 | 3.878 | 1.7432 / 49.34 | element 1 |
| 2 | -30.5842 | 0.1001 | 1.63387 / 23.38 | element 2 |
| 3 | -167.1523 | d3 | air | asphere |
| 4 | 331.7471 | 0.8 | 1.85135 / 40.1 | element 3, asphere |
| 5 | 6.561 | 2.7714 | air | asphere |
| 6 | -98.0412 | 1.3706 | 1.94595 / 17.98 | element 4 |
| 7 | -14.2755 | 0.7 | 1.7432 / 49.34 | element 5 |
| 8 | 118.5805 | d8 | air | asphere |
| 9 | infinity | 0 | air | stop |
| 10 | 4.7451 | 2.345 | 1.59201 / 67.02 | element 6, asphere |
| 11 | -22.1177 | 0.101 | air | asphere |
| 12 | 6.4853 | 1.6679 | 1.497 / 81.54 | element 7 |
| 13 | -6.8834 | 0.572 | 1.62004 / 36.26 | element 8 |
| 14 | 3.2387 | d14 | air |  |
| 15 | 21.9061 | 2.945 | 1.52542 / 55.78 | element 9, asphere |
| 16 | -13.2508 | d16 | air | asphere |
| 17 | infinity | 0.4 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 7.1261E-06 | -9.5994E-11 | 2.8435E-10 | -3.3886E-12 | 0 |
| 4 | 0 | -2.2711E-04 | 1.6054E-05 | -7.9231E-07 | 1.7115E-08 | -1.463E-10 |
| 5 | 0 | 7.4976E-06 | 1.9171E-05 | -2.5872E-07 | 1.4664E-09 | -1.1648E-09 |
| 8 | 0 | -3.9092E-04 | -4.5615E-06 | -1.9641E-07 | 1.1959E-08 | 2.3141E-10 |
| 10 | 0 | -3.5333E-04 | 2.1251E-05 | 2.3517E-09 | 7.4353E-07 | -1.0754E-08 |
| 11 | 0 | 1.0797E-03 | 6.3243E-05 | -1.048E-07 | 1.6437E-06 | -4.0748E-08 |
| 15 | 0.1753 | 2.4585E-04 | -4.0236E-06 | -1.6021E-07 | 0 | 0 |
| 16 | -12.8225 | 3.7539E-06 | -1.4288E-05 | 6.8251E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.04205 | mm | 0.0202 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.89017 | mm | 0.0196 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.35 deg, position 1 | 3.83 | mm | 0.0766 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 15.62612 | mm | 0.0625 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 2.89599 | mm | 0.0116 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 13.46 deg, position 2 | 3.83 | mm | 0.0766 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 48.6093 | mm | 0.194 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.08258 | mm | 0.0243 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.43 deg, position 3 | 3.83 | mm | 0.0766 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
