# Zoom lens, 17 elements, 24.72 to 116.383 mm, f/4.07 to 4.08

- lens: US12061324B2/example-2
- source: US12061324B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.72 to 116.383
- f_number: 4.07 to 4.08
- half_field_deg: 43.13 to 9.84
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Optical system, optical apparatus and method for
manufacturing the optical system". It has 17 elements and 3 aspheric surfaces. The focal length is
24.72 to 116.383 mm at f/4.07 to 4.08, with a half field of 43.13 to 9.84 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d21 | d26 | d31 |
|---|---|---|---|---|---|---|---|---|
| 1 | 24.72 | 4.07 | 43.1295 | 1.5 | 24.608 | 2.869 | 14.054 | 32.882857 |
| 2 | 49.985 | 4.067 | 21.9925 | 19.687 | 10.433 | 10.044 | 6.884 | 42.858061 |
| 3 | 116.383 | 4.075 | 9.84 | 47.442 | 1.5 | 14.916 | 2 | 55.055326 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 200 | 1.2 | 1.84944 / 22.29 | element 1 |
| 2 | 112.1433 | 7.349 | 1.49782 / 82.57 | element 2 |
| 3 | -312.8202 | 0.1 | air |  |
| 4 | 58.2503 | 5.717 | 1.59159 / 54.5 | element 3 |
| 5 | 133.8691 | d5 | air |  |
| 6 | 68.147 | 1.05 | 1.95375 / 32.33 | element 4, asphere |
| 7 | 17.4165 | 6.493 | air |  |
| 8 | -50.3582 | 1.2 | 1.66903 / 45.08 | element 5 |
| 9 | 35.8275 | 0.1 | air |  |
| 10 | 36.5847 | 6.379 | 1.84706 / 22.34 | element 6 |
| 11 | -41.5135 | 0.788 | air |  |
| 12 | -27.9049 | 1.2 | 1.61571 / 50.69 | element 7 |
| 13 | -1318.7298 | d13 | air | asphere |
| 14 | 42.1309 | 3.781 | 1.62079 / 50.23 | element 8 |
| 15 | -94.8506 | 0.1 | air |  |
| 16 | infinity | 0.1 | air | stop |
| 17 | 39.336 | 1.2 | 1.93546 / 24.49 | element 9 |
| 18 | 18.6516 | 5.4 | 1.49996 / 81.44 | element 10 |
| 19 | -167.5548 | 0.1 | air |  |
| 20 | 47.0667 | 2.967 | 1.59687 / 53.64 | element 11 |
| 21 | -353.8814 | d21 | air |  |
| 22 | -35.3984 | 3.883 | 1.92286 / 20.88 | element 12 |
| 23 | -18.1059 | 1.2 | 1.68303 / 40.83 | element 13 |
| 24 | -151.7646 | 2.275 | air |  |
| 25 | -61.3676 | 1.2 | 1.67769 / 52.63 | element 14 |
| 26 | 323.5273 | d26 | air |  |
| 27 | 128.2898 | 5.951 | 1.50114 / 80.83 | element 15, asphere |
| 28 | -24.912 | 0.1 | air |  |
| 29 | 72.704 | 7.368 | 1.69764 / 43.43 | element 16 |
| 30 | -24.4398 | 4.083 | 1.89451 / 29.27 | element 17 |
| 31 | 82.682 | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -3.63E-06 | -9.23E-09 | 2.66E-11 | -7.08E-14 |
| 13 | 0 | -1.3E-05 | -9.67E-09 | -4.06E-11 | 0 |
| 27 | 0 | -1.5E-05 | 9.99E-09 | -2.45E-11 | 3.21E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.72 | mm | 0.0989 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 32.884 | mm | 0.132 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.1295 deg, position 1 | 21.6 | mm | 0.432 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 49.985 | mm | 0.2 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 42.859 | mm | 0.171 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 116.383 | mm | 0.466 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 55.059 | mm | 0.22 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
