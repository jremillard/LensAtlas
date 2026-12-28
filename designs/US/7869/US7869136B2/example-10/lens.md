# Zoom lens, 17 elements, 4.67 to 93.13 mm, f/2.85 to 5.15

- lens: US7869136B2/example-10
- source: US7869136B2
- example: Example 10, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.67 to 93.13
- f_number: 2.85 to 5.15
- half_field_deg: 38.89 to 2.17
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image forming optical system and electronic
image pickup apparatus using the same". It has 17 elements and 6 aspheric surfaces. The focal length
is 4.67 to 93.13 mm at f/2.85 to 5.15, with a half field of 38.89 to 2.17 degrees. The table gives 3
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
| 1 | 4.67 | 2.85 | 38.89 | 1 | 25.51 | 1.67 | 4.63 |
| 2 | 20.84 | 4.4 | 9.595 | 19.61 | 8.65 | 16.59 | 6.26 |
| 3 | 93.13 | 5.15 | 2.165 | 37.43 | 2.3 | 27.97 | 1.2 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.43 | 4.03 | 1.497 / 81.54 | element 1 |
| 2 | 3560.059 | 0.1 | air |  |
| 3 | 37.9 | 1.14 | 1.94595 / 17.98 | element 2 |
| 4 | 24.736 | 0.73 | 1.69952 / 16.99 | element 3 |
| 5 | 27.816 | 4.15 | 1.72 / 43.69 | element 4 |
| 6 | 93.987 | d6 | air |  |
| 7 | 96.799 | 1.1 | 1.883 / 40.76 | element 5 |
| 8 | 8.027 | 4.79 | air |  |
| 9 | -46.254 | 0.8 | 1.883 / 40.76 | element 6 |
| 10 | 12.396 | 0.01 | 1.514 / 42.83 | element 7 |
| 11 | 12.396 | 4.87 | 1.78472 / 25.68 | element 8 |
| 12 | -12.684 | 1.15 | air |  |
| 13 | -11.499 | 0.8 | 1.7725 / 49.6 | element 9 |
| 14 | -173.275 | d14 | air | asphere |
| 15 | infinity | 1.3 | air | stop |
| 16 | 10.743 | 4.93 | 1.58913 / 61.14 | element 10, asphere |
| 17 | -78.051 | 0.1 | air |  |
| 18 | 28.041 | 2.77 | 1.84666 / 23.78 | element 11 |
| 19 | 10.392 | 1.42 | air |  |
| 20 | 13.283 | 3.12 | 1.497 / 81.54 | element 12 |
| 21 | -36.985 | 0.64 | air |  |
| 22 | 77.099 | 1.36 | 1.53071 / 55.69 | element 13, asphere |
| 23 | 46.336 | d23 | air | asphere |
| 24 | 19.13 | 2.68 | 1.497 / 81.54 | element 14 |
| 25 | -119.09 | 0.01 | 1.514 / 42.83 | element 15 |
| 26 | -119.09 | 0.82 | 1.804 / 46.57 | element 16 |
| 27 | 76.031 | d27 | air |  |
| 28 | 147.374 | 1.63 | 1.53071 / 55.69 | element 17, asphere |
| 29 | -67.939 | 1.09 | air | asphere |
| 30 | infinity | 4 | 1.5168 / 64.2 |  |
| 31 | infinity | 1.03 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 14 | 0 | -8.03513E-05 | -1.67633E-06 | 9.30749E-08 | -1.8376E-09 | 0 |
| 16 | 0 | -8.77784E-05 | -1.01116E-06 | 5.6418E-08 | -2.23368E-09 | 3.59187E-11 |
| 22 | 0 | -2.17277E-04 | 5.36299E-06 | -5.28517E-07 | 1.1033E-08 | -1.3725E-10 |
| 23 | 0 | -1.09771E-04 | 5.91402E-06 | -5.0913E-07 | 8.38419E-09 | -4.36735E-11 |
| 28 | 0 | 6.78553E-04 | -1.66161E-05 | -1.54939E-06 | 2.20507E-08 | 0 |
| 29 | 0 | 1.05976E-03 | -1.53037E-05 | -3.28541E-06 | 7.26883E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.67 | mm | 0.0187 | printed | TABLE-US-00010 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.76 | mm | 0.019 | printed | TABLE-US-00010 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.89 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 20.84 | mm | 0.0834 | printed | TABLE-US-00010 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.75 | mm | 0.019 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 93.13 | mm | 0.373 | printed | TABLE-US-00010 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.75 | mm | 0.0466 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
