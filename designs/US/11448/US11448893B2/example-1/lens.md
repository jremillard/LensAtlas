# Zoom lens, 20 elements, 14.4 to 27.39 mm, f/2.91 to 2.89

- lens: US11448893B2/example-1
- source: US11448893B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.4 to 27.39
- f_number: 2.91 to 2.89
- half_field_deg: 57.5 to 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by NIKON CORPORATION from the patent "Zoom optical system, optical apparatus and method
for manufacturing the zoom optical system". It has 20 elements and 3 aspheric surfaces. The focal
length is 14.4 to 27.39 mm at f/2.91 to 2.89, with a half field of 57.5 to 37.5 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 21.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d11 | d18 | d20 | d21 | d27 | d36 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 14.4 | 2.91 | 57.5 | 32.973 | 9.159 | 2 | 2.66 | 17.759 | 38.10651 |
| 2 | 17.23 | 2.89 | 51.6 | 21.896 | 10.341 | 5.151 | 3.799 | 13.867 | 40.846589 |
| 3 | 27.39 | 2.89 | 37.5 | 1.3 | 14.876 | 14.545 | 3.225 | 1.7 | 53.651871 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55 | 3 | 1.804 / 46.6 | element 1 |
| 2 | 33.5 | 10.427 | air |  |
| 3 | 51.62844 | 2.8 | 1.74389 / 49.5 | element 2 |
| 4 | 20.67504 | 14 | air | asphere |
| 5 | 200 | 1.9 | 1.741 / 52.7 | element 3 |
| 6 | 45.64422 | 0.2 | 1.56093 / 36.6 | element 4 |
| 7 | 50.13418 | 10.179 | air | asphere |
| 8 | -75.13583 | 2 | 1.59319 / 67.9 | element 5 |
| 9 | 550.33482 | 0.2 | air |  |
| 10 | 67.70943 | 5.778 | 1.883 / 40.8 | element 6 |
| 11 | -402.55306 | d11 | air |  |
| 12 | 177.49958 | 1.15 | 1.7725 / 49.6 | element 7 |
| 13 | 30.49583 | 5.835 | 1.48749 / 70.4 | element 8 |
| 14 | -230.74721 | 0.2 | air |  |
| 15 | 149.51579 | 2.03 | 1.48749 / 70.4 | element 9 |
| 16 | 3489.2125 | 0.2 | air |  |
| 17 | 70.18794 | 2.622 | 1.7725 / 49.6 | element 10 |
| 18 | 414.22996 | d18 | air |  |
| 19 | 263.50107 | 3.241 | 1.437 / 95.1 | element 11 |
| 20 | -57.92782 | d20 | air |  |
| 21 | infinity | d21 | air | stop |
| 22 | -59.84186 | 1.15 | 1.59349 / 67 | element 12 |
| 23 | 1425.5444 | 2.5 | air |  |
| 24 | -91.74637 | 1.15 | 1.6968 / 55.5 | element 13 |
| 25 | 57.64649 | 0.239 | air |  |
| 26 | 59.91277 | 2.7 | 1.902 / 25.3 | element 14 |
| 27 | 995.42001 | d27 | air |  |
| 28 | 30 | 1.728 | 1.741 / 52.7 | element 15 |
| 29 | 21.96258 | 8.5 | 1.49782 / 82.5 | element 16 |
| 30 | -102.29375 | 1.365 | air |  |
| 31 | 37.40001 | 1.15 | 1.816 / 46.6 | element 17 |
| 32 | 19.57636 | 10.175 | 1.55332 / 71.7 | element 18 |
| 33 | -44.35841 | 1.026 | air |  |
| 34 | -42.75639 | 1.15 | 1.90265 / 35.7 | element 19 |
| 35 | 42.01112 | 6.189 | 1.59319 / 67.9 | element 20 |
| 36 | -50.95836 | d36 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | -1.0246 | 7.88053E-07 | 3.76444E-09 | 1.1647E-12 |
| 7 | -0.5632 | 5.36445E-06 | -5.62569E-09 | 2.32198E-12 |
| 36 | 0.2602 | 8.86603E-06 | 3.65812E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.4 | mm | 0.0576 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.105 | mm | 0.152 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 57.5 deg, position 1 | 21.6 | mm | 0.432 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 17.23 | mm | 0.0689 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 40.845 | mm | 0.163 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 27.39 | mm | 0.11 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 53.65 | mm | 0.215 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
