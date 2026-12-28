# Zoom lens, 11 elements, 5.045 to 58.729 mm, f/2.85 to 3.71

- lens: US7593165B2/example-1
- source: US7593165B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.045 to 58.729
- f_number: 2.85 to 3.71
- half_field_deg: 38.67 to 3.71
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Zoom lens and image sensing apparatus". It
has 11 elements and 5 aspheric surfaces. The focal length is 5.045 to 58.729 mm at f/2.85 to 3.71,
with a half field of 38.67 to 3.71 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d17 | d19 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.045 | 2.85 | 38.671 | 0.5 | 22.9742 | 1.8999 | 3.2241 | 1.201119 |
| 2 | 17.457 | 3.675 | 12.113 | 13.325 | 8.4067 | 4.8632 | 5.6089 | 1.200969 |
| 3 | 58.729 | 3.71 | 3.715 | 25.5846 | 2.0879 | 3.8758 | 6.9544 | 1.19975 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.749 | 1.5 | 1.84666 / 23.78 | element 1 |
| 2 | 26.496 | 4.76 | 1.48749 / 70.45 | element 2 |
| 3 | 452.582 | 0.1 | air |  |
| 4 | 26.644 | 3.3 | 1.8042 / 46.49 | element 3 |
| 5 | 83.835 | d5 | air |  |
| 6 | 36.603 | 0.9 | 1.883 / 40.8 | element 4 |
| 7 | 8.6 | 4.3 | air |  |
| 8 | -16.472 | 0.7 | 1.72916 / 54.66 | element 5 |
| 9 | 12.459 | 1.3 | air |  |
| 10 | 15.204 | 2 | 1.92286 / 20.88 | element 6 |
| 11 | 77.446 | d11 | air |  |
| 12 | infinity | 0.1 | air | stop |
| 13 | 17.629 | 1.6 | 1.8061 / 40.71 | element 7, asphere |
| 14 | -60.832 | 2.3 | air |  |
| 15 | 20.004 | 2 | 1.84666 / 23.78 | element 8 |
| 16 | 7.873 | 3.1 | 1.5168 / 64.2 | element 9 |
| 17 | -11.795 | d17 | air |  |
| 18 | 20.184 | 2.3 | 1.607 / 27.1 | element 10, asphere |
| 19 | 5.706 | d19 | air | asphere |
| 20 | 32.453 | 3.5 | 1.53048 / 55.72 | element 11, asphere |
| 21 | -11.189 | 3.437 | air | asphere |
| 22 | infinity | 1.1 | 1.5168 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0 | -1.2187E-04 | -2.8444E-06 | 3.0018E-07 | -1.2141E-08 |
| 18 | 0 | -4.9561E-04 | 4.569E-05 | -3.7376E-06 | 1.354E-07 |
| 19 | 0 | -5.1491E-04 | 1.1034E-04 | -1.1945E-05 | 4.49E-07 |
| 20 | 0 | 7.4489E-04 | 4.3708E-05 | -1.547E-06 | 3.0185E-08 |
| 21 | 0 | 6.3073E-04 | 4.5911E-05 | -1.5436E-06 | 4.7787E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.045 | mm | 0.0202 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.2 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.671 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 17.457 | mm | 0.0698 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.2 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 58.729 | mm | 0.235 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.2 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
