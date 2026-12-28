# Zoom lens, 7 elements, 14.37 to 41.394 mm, f/3.71 to 5.83

- lens: US9465204B2/example-5
- source: US9465204B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.37 to 41.394
- f_number: 3.71 to 5.83
- half_field_deg: 41.55 to 14.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and image pickup apparatus using the
same". It has 7 elements and 11 aspheric surfaces. The focal length is 14.37 to 41.394 mm at f/3.71
to 5.83, with a half field of 41.55 to 14.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 14.37 | 3.707 | 41.55 | 19.793 | 1.831 | 7.152 |
| 2 | 24.361 | 4.483 | 24.45 | 8.008 | 6.211 | 10.266 |
| 3 | 41.394 | 5.828 | 14.6 | 0.908 | 13.087 | 14.865 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -461.393 | 0.8 | 1.864 / 40.58 | element 1, asphere |
| 2 | 11.063 | 2.637 | air | asphere |
| 3 | 18.993 | 2.251 | 1.92286 / 20.88 | element 2, asphere |
| 4 | 46.13 | d4 | air | asphere |
| 5 | 11.342 | 1.969 | 1.75501 / 51.16 | element 3, asphere |
| 6 | 81.309 | 1.264 | air | asphere |
| 7 | infinity | 2.052 | air | stop |
| 8 | 24.185 | 0.4 | 1.6668 / 33.05 | element 4 |
| 9 | 6.053 | 3.389 | 1.55332 / 71.68 | element 5 |
| 10 | 200 | d10 | air | asphere |
| 11 | 282.863 | 0.5 | 1.53071 / 55.69 | element 6, asphere |
| 12 | 13.402 | d12 | air | asphere |
| 13 | 156.989 | 3.483 | 1.76802 / 49.24 | element 7, asphere |
| 14 | -29.889 | 14.059 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.3367E-05 | -2.5655E-07 | 8.0868E-10 | 0 |
| 2 | 0 | -4.4507E-05 | -2.7242E-07 | -7.2137E-09 | 0 |
| 3 | 0 | -4.9213E-05 | 0 | 0 | 0 |
| 4 | 0 | -5.7E-05 | 0 | 0 | 0 |
| 5 | 0 | -2.2138E-05 | 0 | 0 | 0 |
| 6 | 0 | 3.7409E-06 | 2.5909E-08 | 0 | 0 |
| 10 | 0 | 1.8E-04 | 2.1105E-06 | -7E-09 | 0 |
| 11 | 0 | -4.7516E-06 | -9.9206E-06 | 5.182E-07 | -9.8198E-09 |
| 12 | 0 | -4.9496E-07 | -6.6995E-06 | 2.9424E-07 | -5.4932E-09 |
| 13 | 0 | -2E-05 | 8.4626E-08 | 3.4E-09 | -3.6422E-11 |
| 14 | 0 | -1.1571E-05 | -2.7433E-07 | 7.3343E-09 | -4.8697E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.37 | mm | 0.0575 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.058 | mm | 0.0562 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.55 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 24.361 | mm | 0.0974 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 14.058 | mm | 0.0562 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 41.394 | mm | 0.166 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 14.058 | mm | 0.0562 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
