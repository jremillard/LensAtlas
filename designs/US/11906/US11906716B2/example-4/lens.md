# Zoom lens, 17 elements, 24.7 to 67.9 mm, f/2.92

- lens: US11906716B2/example-4
- source: US11906716B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.7 to 67.9
- f_number: 2.92
- half_field_deg: 42.54 to 16.92
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom optical system, optical apparatus and method
for manufacturing the zoom optical system". It has 17 elements and 4 aspheric surfaces. The focal
length is 24.7 to 67.9 mm at f/2.92, with a half field of 42.54 to 16.92 degrees. The table gives 3
positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d18 | d21 | d27 | d33 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 24.7 | 2.92 | 42.54 | 2 | 20.342 | 10.475 | 4.711 | 5.973 | 11.755537 |
| 2 | 50 | 2.92 | 22.63 | 16.966 | 6.266 | 3.778 | 14.758 | 2.03 | 26.424295 |
| 3 | 67.9 | 2.92 | 16.92 | 30.403 | 2 | 2.048 | 17 | 2 | 30.20645 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 500 | 2.5 | 1.84666 / 23.8 | element 1 |
| 2 | 128.5654 | 5.629 | 1.7725 / 49.62 | element 2 |
| 3 | 1528.3565 | 0.2 | air |  |
| 4 | 51.0685 | 4.893 | 1.816 / 46.59 | element 3 |
| 5 | 84.5957 | d5 | air |  |
| 6 | 150.2756 | 2 | 1.74389 / 49.53 | element 4, asphere |
| 7 | 19.5218 | 9.332 | air |  |
| 8 | -70.599 | 1.3 | 1.83481 / 42.73 | element 5 |
| 9 | 68.8663 | 0.377 | air |  |
| 10 | 44.7171 | 5.665 | 1.78472 / 25.64 | element 6 |
| 11 | -66.3119 | 4.463 | air |  |
| 12 | -25.4625 | 1.3 | 1.603 / 65.44 | element 7 |
| 13 | -54.4747 | d13 | air |  |
| 14 | infinity | 1.5 | air | stop |
| 15 | 93.5557 | 2.758 | 1.58913 / 61.15 | element 8, asphere |
| 16 | 731.3943 | 0.2 | air |  |
| 17 | 45.88 | 5.212 | 1.59319 / 67.9 | element 9 |
| 18 | -126.9127 | d18 | air |  |
| 19 | 57.24 | 1.3 | 1.738 / 32.33 | element 10 |
| 20 | 21.3782 | 8.742 | 1.49782 / 82.57 | element 11 |
| 21 | -52.7685 | d21 | air |  |
| 22 | -23.6692 | 1.2 | 1.738 / 32.33 | element 12 |
| 23 | -59.4644 | 0.2 | air |  |
| 24 | 110.3346 | 5.8 | 1.59349 / 67 | element 13 |
| 25 | -32.1046 | 4.444 | air |  |
| 26 | -114.5585 | 3.326 | 1.74389 / 49.53 | element 14 |
| 27 | -41.8456 | d27 | air | asphere |
| 28 | -51.0521 | 2.929 | 1.94594 / 17.98 | element 15 |
| 29 | -33.3238 | 0.2 | air |  |
| 30 | -98.8101 | 1.5 | 1.85108 / 40.12 | element 16, asphere |
| 31 | 58.4711 | 6.329 | air |  |
| 32 | -25.4692 | 1.4 | 1.6968 / 55.52 | element 17 |
| 33 | -42.7921 | d33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 4.65692E-06 | -1.64542E-09 | 3.72186E-13 | 4.82369E-15 |
| 15 | 0 | -3.70657E-06 | 3.18672E-09 | -1.82835E-11 | 3.59863E-14 |
| 27 | 0 | 1.13375E-05 | -1.49475E-08 | 6.38011E-11 | -1.10074E-13 |
| 30 | 0 | -5.84233E-06 | -2.49185E-08 | 2.2668E-11 | -7.54165E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.7 | mm | 0.0988 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 11.75 | mm | 0.047 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.54 deg, position 1 | 21.6 | mm | 0.432 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 26.42 | mm | 0.106 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 67.9 | mm | 0.272 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 30.21 | mm | 0.121 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
