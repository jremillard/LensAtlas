# Zoom lens, 11 elements, 18.03 to 68.66 mm, f/2.88 to 5.94

- lens: US8976271B2/example-7
- source: US8976271B2
- example: Numerical Example 7, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.03 to 68.66
- f_number: 2.88 to 5.94
- half_field_deg: 33.69 to 11.25
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Optical system and image pickup apparatus".
It has 11 elements and 6 aspheric surfaces. The focal length is 18.03 to 68.66 mm at f/2.88 to 5.94,
with a half field of 33.69 to 11.25 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 20.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d12 | d20 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 18.03 | 2.88 | 33.69 | 1.1 | 23.85 | 0.77 | 11.46 | 6.32 |
| 2 | 47.42 | 4.57 | 15.83 | 14.03 | 6.03 | 2.42 | 29.23 | 5.03 |
| 3 | 68.66 | 5.94 | 11.25 | 20.22 | 0.99 | 16.5 | 23.11 | 6.09 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 219.691 | 1.98 | 1.84666 / 23.9 | element 1 |
| 2 | 77.011 | 0.8 | air |  |
| 3 | 110.857 | 2.79 | 1.7725 / 49.6 | element 2 |
| 4 | -1566.128 | 0.29 | air |  |
| 5 | 57.811 | 3.26 | 1.7725 / 49.6 | element 3 |
| 6 | 516.857 | d6 | air |  |
| 7 | 1449.562 | 1.45 | 1.854 / 40.4 | element 4, asphere |
| 8 | 17.597 | 6.32 | air | asphere |
| 9 | -62.504 | 1.16 | 1.691 / 54.8 | element 5 |
| 10 | 79.992 | 0.17 | air |  |
| 11 | 27.282 | 2.67 | 1.94595 / 18 | element 6 |
| 12 | 61.859 | d12 | air |  |
| 13 | 15.625 | 3.02 | 1.85135 / 40.1 | element 7, asphere |
| 14 | 127.225 | 0.37 | air | asphere |
| 15 | 13.245 | 3.6 | 1.7725 / 49.6 | element 8 |
| 16 | 2319.692 | 0.7 | 1.80518 / 25.4 | element 9 |
| 17 | 8.119 | 1.97 | air |  |
| 18 | -1265.485 | 1.74 | 1.48749 / 70.2 | element 10 |
| 19 | -42.123 | 0.98 | air |  |
| 20 | infinity | d20 | air | stop |
| 21 | infinity | d21 | air |  |
| 22 | 600.625 | 5.12 | 1.58313 / 59.4 | element 11, asphere |
| 23 | -35.796 | d23 | air | asphere |
| 24 | infinity | 1.21 | 1.51633 / 64.1 |  |
| 25 | infinity | 1.51 | air |  |
| 26 | infinity | 0.6 | 1.51633 / 64.1 |  |
| 27 | infinity | 2.34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 7951.28 | -8.46681E-06 | 1.45376E-08 | 0 | 0 |
| 8 | 0.372976 | -1.13801E-05 | -4.4967E-09 | -4.98598E-10 | 1.72434E-12 |
| 13 | -0.206246 | -1.23394E-05 | 1.79103E-07 | -4.52541E-09 | 2.60955E-11 |
| 14 | -58.6105 | 8.28096E-06 | 1.05159E-07 | -2.3073E-09 | 0 |
| 22 | 1816.24 | -1.28722E-05 | 2.00678E-07 | -8.68491E-10 | 0 |
| 23 | 1.08981 | -2.12065E-05 | 2.34886E-07 | -9.22692E-10 | 3.325E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.03 | mm | 0.0721 | printed | TABLE-US-00008 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 2.34 | mm | 0.00936 | printed | TABLE-US-00008 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.69 deg, position 1 | 12.02 | mm | 0.24 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 47.42 | mm | 0.19 | printed | TABLE-US-00008 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 2.34 | mm | 0.0237 | printed | TABLE-US-00008 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 15.83 deg, position 2 | 13.45 | mm | 0.269 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 68.66 | mm | 0.275 | printed | TABLE-US-00008 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 2.34 | mm | 0.0343 | printed | TABLE-US-00008 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 11.25 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `bf_1` (calculated 2.39622), `bf_2` (calculated 2.44794), `bf_3` (calculated
  2.49492): printed back focus 2.34 is the fixed last spacing; the paraxial focus of the tabulated
  data lies 0.06-0.15 mm behind it.
- **Doubtful values** `ih_1` (calculated 10.5164), `ih_2` (calculated 13.0243), `ih_3` (calculated
  13.1013): the printed height is that without distortion.
