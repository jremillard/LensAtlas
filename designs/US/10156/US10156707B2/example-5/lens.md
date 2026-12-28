# Zoom lens, 8 elements, 4.63 to 34.92 mm, f/3.78 to 6.79

- lens: US10156707B2/example-5
- source: US10156707B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.63 to 34.92
- f_number: 3.78 to 6.79
- half_field_deg: 42 to 6.62
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus and method for
manufacturing the zoom lens". It has 8 elements and 8 aspheric surfaces. The focal length is 4.63 to
34.92 mm at f/3.78 to 6.79, with a half field of 42 to 6.62 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 4.63 | 3.78 | 42 | 0.322 | 10.249 | 5.115 | 2.914 |
| 2 | 12.5 | 5.51 | 18.29 | 4.693 | 4.071 | 9.478 | 4.639 |
| 3 | 34.92 | 6.79 | 6.625 | 11.924 | 0.814 | 14.187 | 4.005 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.7575 | 0.4 | 1.8467 / 23.8 | element 1 |
| 2 | 11.3 | 2.4 | 1.6226 / 58.19 | element 2 |
| 3 | -120.565 | d3 | air | asphere |
| 4 | -78.1193 | 0.3 | 1.8348 / 42.73 | element 3 |
| 5 | 5.2385 | 1.8 | air |  |
| 6 | -35.8816 | 0.6 | 1.5311 / 55.9 | element 4, asphere |
| 7 | 7.4375 | 0.2 | air | asphere |
| 8 | 7.6077 | 1 | 1.946 / 17.98 | element 5 |
| 9 | 17.475 | d9 | air |  |
| 10 | infinity | -0.2 | air | stop |
| 11 | 3.7732 | 2 | 1.5891 / 61.24 | element 6, asphere |
| 12 | -8.8998 | 0.2 | air | asphere |
| 13 | 149.9138 | 1 | 1.6349 / 23.96 | element 7 |
| 14 | 4.8199 | d14 | air | asphere |
| 15 | 19.3 | 1.4 | 1.5311 / 55.9 | element 8, asphere |
| 16 | -52.098 | d16 | air | asphere |
| 17 | infinity | 0.5 | 1.5168 / 63.88 |  |
| 18 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.55E-05 | 1.57E-08 | 0 | 0 |
| 6 | 0 | -3.66E-03 | 2.77E-04 | -6.32E-06 | -1.69E-07 |
| 7 | 0 | -3.79E-03 | 3.93E-04 | -1.45E-05 | 0 |
| 11 | 0 | -6.8E-04 | 2.1E-06 | 0 | 0 |
| 12 | 0 | 2.44E-03 | 9.11E-06 | 0 | 0 |
| 14 | 0 | 3.09E-03 | 2.1E-04 | 1.12E-04 | 0 |
| 15 | 0 | 1.51E-04 | 1.6E-05 | -2.38E-07 | 0 |
| 16 | 0 | 6.25E-05 | 4.98E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.63 | mm | 0.0185 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42 deg, position 1 | 3.25 | mm | 0.065 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 12.5 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 18.29 deg, position 2 | 4.05 | mm | 0.081 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 34.92 | mm | 0.14 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.625 deg, position 3 | 4.05 | mm | 0.081 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
