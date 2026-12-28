# Zoom lens, 9 elements, 5.13 to 34.14 mm, f/3.77 to 5.74

- lens: US8284497B2/example-3
- source: US8284497B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.13 to 34.14
- f_number: 3.77 to 5.74
- half_field_deg: 39.7 to 6.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus, and method for
manufacturing zoom lens". It has 9 elements and 6 aspheric surfaces. The focal length is 5.13 to
34.14 mm at f/3.77 to 5.74, with a half field of 39.7 to 6.95 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d16 | d18 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.13 | 3.77 | 39.7 | 0.57845 | 9.98 | 1.93061 | 3.52338 | 0.403664 |
| 2 | 13.22 | 5.26 | 17.35 | 6.74802 | 4.51736 | 6.94342 | 3.88512 | 0.404193 |
| 3 | 34.14 | 5.74 | 6.95 | 14.63847 | 0.78594 | 8.91209 | 3.32684 | 0.403059 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.6074 | 0.8 | 1.94595 / 17.98 | element 1 |
| 2 | 14.1943 | 3.9 | 1.85135 / 40.1 | element 2 |
| 3 | 181.4111 | d3 | air | asphere |
| 4 | 47.9081 | 0.8 | 1.883 / 40.77 | element 3 |
| 5 | 5.8059 | 2.4 | air |  |
| 6 | -1000 | 0.7 | 1.85135 / 40.04 | element 4, asphere |
| 7 | 7.3544 | 0.45 | air | asphere |
| 8 | 8.7633 | 1.4 | 1.94595 / 17.98 | element 5 |
| 9 | 40.2377 | d9 | air |  |
| 10 | infinity | 0.5 | air | stop |
| 11 | 4.8464 | 2 | 1.49697 / 82.42 | element 6, asphere |
| 12 | -7.6552 | 0.45 | air | asphere |
| 13 | 5.7409 | 1.4 | 1.7725 / 49.61 | element 7 |
| 14 | 193.2589 | 0.45 | 1.90366 / 31.27 | element 8 |
| 15 | 3.2011 | 0.6 | air |  |
| 16 | infinity | d16 | air |  |
| 17 | 21.3643 | 2.3 | 1.53113 / 56.19 | element 9, asphere |
| 18 | -15.9966 | d18 | air |  |
| 19 | infinity | 0.21 | 1.5168 / 64.12 |  |
| 20 | infinity | 0.39 | air |  |
| 21 | infinity | 0.5 | 1.5168 / 64.12 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 5.6583E-06 | -4.0379E-09 | 0 | 0 |
| 6 | 0 | -2.9961E-03 | 2.6624E-04 | -9.944E-06 | 1.4579E-07 |
| 7 | 0.4816 | -3.3778E-03 | 3.0962E-04 | -1.2459E-05 | 1.9213E-07 |
| 11 | -1.0877 | -8.8659E-04 | -5.7301E-05 | 0 | 0 |
| 12 | -0.6323 | 5.7087E-05 | -6.8029E-05 | 0 | 0 |
| 17 | -3.0974 | 3.0091E-04 | 1.839E-05 | -1.0409E-06 | 2.2784E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.13 | mm | 0.0205 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.781 | mm | 0.0191 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.7 deg, position 1 | 4.05 | mm | 0.081 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 13.22 | mm | 0.0529 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.143 | mm | 0.0206 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 34.14 | mm | 0.137 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.585 | mm | 0.0183 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
