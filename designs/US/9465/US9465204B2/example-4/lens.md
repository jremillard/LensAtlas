# Zoom lens, 8 elements, 14.323 to 41.582 mm, f/3.65 to 5.8

- lens: US9465204B2/example-4
- source: US9465204B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.323 to 41.582
- f_number: 3.65 to 5.8
- half_field_deg: 41.85 to 14.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and image pickup apparatus using the
same". It has 8 elements and 6 aspheric surfaces. The focal length is 14.323 to 41.582 mm at f/3.65
to 5.8, with a half field of 41.85 to 14.6 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d12 | d14 |
|---|---|---|---|---|---|---|
| 1 | 14.323 | 3.645 | 41.85 | 17.997 | 1.268 | 10.105 |
| 2 | 24.252 | 4.697 | 24.75 | 7.188 | 5.104 | 13.679 |
| 3 | 41.582 | 5.798 | 14.6 | 0.5 | 11.309 | 18.785 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.846 | 0.5 | 1.7725 / 49.6 | element 1 |
| 2 | 10.08 | 4.15 | air |  |
| 3 | -40.189 | 0.76 | 1.53071 / 55.69 | element 2, asphere |
| 4 | 38.53 | 0.19 | air | asphere |
| 5 | 17.821 | 1.7 | 2.00069 / 25.46 | element 3 |
| 6 | 37.691 | d6 | air |  |
| 7 | 12.147 | 2.711 | 1.74156 / 49.21 | element 4, asphere |
| 8 | -62.74 | 1 | air | asphere |
| 9 | infinity | 1.12 | air | stop |
| 10 | 136.852 | 0.52 | 1.74951 / 35.33 | element 5 |
| 11 | 6.962 | 4.2 | 1.497 / 81.54 | element 6 |
| 12 | -15.588 | d12 | air |  |
| 13 | 47.328 | 0.4 | 1.53071 / 55.69 | element 7, asphere |
| 14 | 10.352 | d14 | air | asphere |
| 15 | -99.929 | 2.3 | 1.83481 / 42.73 | element 8 |
| 16 | -26.85 | 15.335 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 6.6785E-05 | -8.8705E-07 | -9.605E-10 | -8.1513E-13 |
| 4 | 0 | 5.6775E-05 | -1.1574E-06 | -1.5695E-11 | 0 |
| 7 | 0 | -2.4426E-05 | -3.5991E-07 | 1.4222E-08 | -7.55E-10 |
| 8 | 0 | 8.751E-05 | -3.4669E-07 | 3.1047E-10 | -5.2955E-10 |
| 13 | 0 | -4.2631E-04 | 8.4142E-06 | 8.5933E-08 | -1.9E-09 |
| 14 | 0 | -4.7992E-04 | 9.9258E-06 | -5.6689E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.323 | mm | 0.0573 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 15.334 | mm | 0.0613 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.85 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 24.252 | mm | 0.097 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 15.334 | mm | 0.0613 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 41.582 | mm | 0.166 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 15.334 | mm | 0.0613 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
