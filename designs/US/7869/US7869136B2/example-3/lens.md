# Zoom lens, 17 elements, 4.68 to 93.09 mm, f/2.85 to 5.18

- lens: US7869136B2/example-3
- source: US7869136B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.68 to 93.09
- f_number: 2.85 to 5.18
- half_field_deg: 39.13 to 2.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image forming optical system and electronic
image pickup apparatus using the same". It has 17 elements and 6 aspheric surfaces. The focal length
is 4.68 to 93.09 mm at f/2.85 to 5.18, with a half field of 39.13 to 2.15 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d14 | d23 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 4.68 | 2.85 | 39.135 | 1 | 26.12 | 1.59 | 4.66 |
| 2 | 19.85 | 4.45 | 10.03 | 18.9 | 8.56 | 16.58 | 6.6 |
| 3 | 93.09 | 5.18 | 2.155 | 40.08 | 2.3 | 27.97 | 1.25 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.578 | 3.83 | 1.497 / 81.54 | element 1 |
| 2 | 1959.863 | 0.1 | air |  |
| 3 | 44.6 | 1.01 | 1.82114 / 24.06 | element 2 |
| 4 | 24.534 | 0.78 | 1.67 / 20 | element 3 |
| 5 | 27.767 | 4.49 | 1.6935 / 53.21 | element 4 |
| 6 | 126.235 | d6 | air |  |
| 7 | 139.991 | 1.1 | 1.883 / 40.76 | element 5 |
| 8 | 8.467 | 4.79 | air |  |
| 9 | -46.254 | 0.8 | 1.883 / 40.76 | element 6 |
| 10 | 12.396 | 0.01 | 1.514 / 42.83 | element 7 |
| 11 | 12.396 | 4.87 | 1.78472 / 25.68 | element 8 |
| 12 | -12.684 | 1.15 | air |  |
| 13 | -11.499 | 0.8 | 1.7725 / 49.6 | element 9 |
| 14 | -133.624 | d14 | air | asphere |
| 15 | infinity | 1.3 | air | stop |
| 16 | 10.743 | 4.93 | 1.58913 / 61.14 | element 10, asphere |
| 17 | -78.051 | 0.1 | air |  |
| 18 | 28.041 | 2.77 | 1.84666 / 23.78 | element 11 |
| 19 | 10.494 | 1.42 | air |  |
| 20 | 13.584 | 3.12 | 1.497 / 81.54 | element 12 |
| 21 | -36.985 | 0.64 | air |  |
| 22 | 90.159 | 1.36 | 1.53071 / 55.69 | element 13, asphere |
| 23 | 47.692 | d23 | air | asphere |
| 24 | 19.13 | 2.68 | 1.497 / 81.54 | element 14 |
| 25 | -119.09 | 0.01 | 1.514 / 42.83 | element 15 |
| 26 | -119.09 | 0.82 | 1.804 / 46.57 | element 16 |
| 27 | 76.031 | d27 | air |  |
| 28 | 147.374 | 1.63 | 1.53071 / 55.69 | element 17, asphere |
| 29 | -67.939 | 1.09 | air | asphere |
| 30 | infinity | 4 | 1.5168 / 64.2 |  |
| 31 | infinity | 0.97 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 14 | 0 | -7.27292E-05 | -1.76848E-06 | 1.00411E-07 | -1.8359E-09 | 0 |
| 16 | 0 | -8.77784E-05 | -1.01116E-06 | 5.6418E-08 | -2.23368E-09 | 3.59187E-11 |
| 22 | 0 | -2.17277E-04 | 5.36299E-06 | -5.28517E-07 | 1.1033E-08 | -1.3725E-10 |
| 23 | 0 | -1.09771E-04 | 5.91402E-06 | -5.0913E-07 | 8.38419E-09 | -4.36735E-11 |
| 28 | 0 | 7.47669E-04 | -3.7606E-05 | -7.34892E-07 | 1.04035E-08 | 0 |
| 29 | 0 | 1.22156E-03 | -4.8987E-05 | -1.82037E-06 | 5.14864E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.68 | mm | 0.0187 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.7 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.135 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 19.85 | mm | 0.0794 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.74 | mm | 0.019 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 93.09 | mm | 0.372 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.73 | mm | 0.0465 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
