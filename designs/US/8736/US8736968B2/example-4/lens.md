# Zoom lens, 20 elements, 28.7 to 291.9 mm, f/3.6 to 5.9

- lens: US8736968B2/example-4
- source: US8736968B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.7 to 291.9
- f_number: 3.6 to 5.9
- half_field_deg: 38.25 to 4.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus having same, and
method of manufacturing zoom lens". It has 20 elements and 3 aspheric surfaces. The focal length is
28.7 to 291.9 mm at f/3.6 to 5.9, with a half field of 38.25 to 4.1 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d23 | d28 | d35 |
|---|---|---|---|---|---|---|---|---|
| 1 | 28.7 | 3.6 | 38.25 | 2.025 | 29.61 | 2.732 | 7.026 | 38.462509 |
| 2 | 96.6 | 5.5 | 12.05 | 37.999 | 13.247 | 7.325 | 2.433 | 63.68895 |
| 3 | 291.9 | 5.9 | 4.1 | 65.478 | 1.208 | 8.459 | 1.3 | 76.649146 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 141.1761 | 1 | 1.8503 / 32.35 | element 1 |
| 2 | 69.4853 | 10.0765 | 1.4978 / 82.52 | element 2 |
| 3 | -889.6155 | 0.1 | air |  |
| 4 | 66.6674 | 6.5001 | 1.603 / 65.47 | element 3 |
| 5 | 381.0871 | d5 | air |  |
| 6 | 79.9451 | 0.1006 | 1.5539 / 38.09 | element 4, asphere |
| 7 | 74.7011 | 1.0028 | 1.804 / 46.58 | element 5 |
| 8 | 17.852 | 7.3031 | air |  |
| 9 | -48.6373 | 1 | 1.816 / 46.63 | element 6 |
| 10 | 58.7199 | 0.1492 | air |  |
| 11 | 33.708 | 4.599 | 1.8467 / 23.77 | element 7 |
| 12 | -45.7479 | 1.1779 | air |  |
| 13 | -26.865 | 1 | 1.816 / 46.63 | element 8 |
| 14 | -8904.0687 | d14 | air |  |
| 15 | infinity | 0.5 | air | stop |
| 16 | 30.7323 | 3.5 | 1.603 / 65.47 | element 9 |
| 17 | -107.2786 | 0.1 | air |  |
| 18 | 48.7571 | 1 | 1.8348 / 42.72 | element 10 |
| 19 | 15.4106 | 5.5 | 1.603 / 65.47 | element 11 |
| 20 | -217.8297 | 0.3 | air |  |
| 21 | 49.0547 | 3.5679 | 1.603 / 65.47 | element 12 |
| 22 | -29.6706 | 1.4591 | 1.8503 / 32.35 | element 13 |
| 23 | -160.3002 | d23 | air |  |
| 24 | -142.1433 | 1 | 1.7725 / 49.61 | element 14 |
| 25 | 16.317 | 2.9126 | 1.8503 / 32.35 | element 15 |
| 26 | 48.2164 | 6.0283 | air |  |
| 27 | -14.4254 | 1 | 1.804 / 46.58 | element 16, asphere |
| 28 | -17.268 | d28 | air |  |
| 29 | -1093.1368 | 4.7467 | 1.5186 / 69.89 | element 17 |
| 30 | -22.8468 | 0.1 | air |  |
| 31 | 42.0285 | 6.9126 | 1.5174 / 52.32 | element 18 |
| 32 | -19.2157 | 1 | 1.8348 / 42.72 | element 19 |
| 33 | -34.6022 | 1.5145 | air |  |
| 34 | -23.6619 | 1 | 1.816 / 46.62 | element 20, asphere |
| 35 | -311.6038 | d35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 3.881 | 1.3626E-06 | -3.8149E-09 | -1.7705E-11 | 1.1444E-13 |
| 27 | -0.2235 | 3.1469E-06 | 2.0215E-09 | 0 | 0 |
| 34 | 0 | -2.9251E-06 | 3.3679E-08 | -1.3515E-11 | 7.4135E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.7 | mm | 0.115 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.462 | mm | 0.154 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.25 deg, position 1 | 21.6 | mm | 0.432 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 96.6 | mm | 0.386 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 63.688 | mm | 0.255 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 12.05 deg, position 2 | 21.6 | mm | 0.432 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 291.9 | mm | 1.17 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 76.6097 | mm | 0.306 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.1 deg, position 3 | 21.6 | mm | 0.432 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- The wide-angle 2ω is printed as 6.5, read as 76.5.
