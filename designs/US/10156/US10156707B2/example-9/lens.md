# Zoom lens, 8 elements, 4.53 to 34.2 mm, f/3.53 to 6.12

- lens: US10156707B2/example-9
- source: US10156707B2
- example: Example 9, TABLE-US-00021 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.53 to 34.2
- f_number: 3.53 to 6.12
- half_field_deg: 42.88 to 6.74
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus and method for
manufacturing the zoom lens". It has 8 elements and 7 aspheric surfaces. The focal length is 4.53 to
34.2 mm at f/3.53 to 6.12, with a half field of 42.88 to 6.74 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 10 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 4.53 | 3.53 | 42.885 | 0.4 | 10.202 | 4 | 3.707 |
| 2 | 12.5 | 5.45 | 18.285 | 3.999 | 3.627 | 10.166 | 4.782 |
| 3 | 34.2 | 6.12 | 6.74 | 12.537 | 0.394 | 12.84 | 4.53 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.2088 | 0.4 | 1.8467 / 23.8 | element 1 |
| 2 | 11.0756 | 2.4 | 1.6226 / 58.19 | element 2 |
| 3 | -240.5554 | d3 | air | asphere |
| 4 | -88.0063 | 0.3 | 1.8348 / 42.73 | element 3 |
| 5 | 4.5877 | 2 | air |  |
| 6 | -100 | 0.6 | 1.5311 / 55.9 | element 4, asphere |
| 7 | 9.6801 | 0.1 | air | asphere |
| 8 | 8.6174 | 1 | 1.946 / 17.98 | element 5 |
| 9 | 21.2278 | d9 | air |  |
| 10 | infinity | 0.2 | air | stop |
| 11 | 3.7223 | 2.4 | 1.5891 / 61.24 | element 6, asphere |
| 12 | -9.3242 | 0.4 | air | asphere |
| 13 | -90 | 0.6 | 1.6355 / 23.89 | element 7 |
| 14 | 5.0319 | d14 | air | asphere |
| 15 | 20 | 1.4 | 1.5311 / 55.9 | element 8, asphere |
| 16 | -45 | d16 | air |  |
| 17 | infinity | 0.5 | 1.5168 / 63.88 |  |
| 18 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 1.47E-05 | -1.66E-08 | 0 |
| 6 | 0 | -6.77E-04 | -9.76E-05 | 7.3E-06 |
| 7 | 0 | -1.29E-03 | -6E-05 | 5.57E-06 |
| 11 | 0 | -6.26E-04 | 0 | 0 |
| 12 | 0 | 2.82E-03 | 1.41E-05 | 0 |
| 14 | 0 | 2.77E-03 | 3.27E-04 | 9.07E-05 |
| 15 | 0 | 4.31E-05 | 1.21E-05 | -2.15E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.53 | mm | 0.0181 | printed | TABLE-US-00021 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.885 deg, position 1 | 3.4 | mm | 0.068 | printed | TABLE-US-00021 or the text next to it |
| f_2 | focal length | position 2 | 12.5 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 18.285 deg, position 2 | 4.05 | mm | 0.081 | printed | TABLE-US-00021 or the text next to it |
| f_3 | focal length | position 3 | 34.2 | mm | 0.137 | printed | TABLE-US-00021 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.74 deg, position 3 | 4.05 | mm | 0.081 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
