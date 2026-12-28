# Camera lens, 20 elements, 71.4 mm, f/4.2

- lens: US8441739B2/example-2
- source: US8441739B2
- example: Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 71.4
- f_number: 4.2
- half_field_deg: 17.23
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Zoom optical system, optical apparatus and
method of manufacturing zoom optical system". It has 20 elements with spherical surfaces only. The
focal length is 71.4 mm at f/4.2, with a half field of 17.23 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.23 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 119.0272 | 2.5 | 1.850239 / 32.28 | element 1 |
| 2 | 68.7833 | 8.8 | 1.49782 / 82.52 | element 2 |
| 3 | -1818.7811 | 0.1 | air |  |
| 4 | 64.3055 | 8.5 | 1.49782 / 82.52 | element 3 |
| 5 | 11508.865 | 1.84 | air |  |
| 6 | -379.9571 | 2 | 1.834686 / 41.78 | element 4 |
| 7 | 41.3382 | 5.2354 | air |  |
| 8 | -83.4183 | 1.8 | 1.496012 / 70.17 | element 5 |
| 9 | 41.6721 | 4.8071 | 1.84666 / 23.78 | element 6 |
| 10 | -256.8116 | 1.7266 | air |  |
| 11 | -64.7335 | 1.8 | 1.816 / 46.62 | element 7 |
| 12 | 299.1015 | 25.924 | air |  |
| 13 | 83.7734 | 2 | 1.834 / 37.16 | element 8 |
| 14 | 37.7766 | 6.6162 | 1.667767 / 57.98 | element 9 |
| 15 | -74.3595 | 16.066 | air |  |
| 16 | -41.1604 | 2.5 | 1.774638 / 33.11 | element 10 |
| 17 | -32.5471 | 2 | 1.688932 / 30.87 | element 11 |
| 18 | -54.8952 | 12.762 | air |  |
| 19 | infinity | 0 | air | stop |
| 20 | 45.9764 | 4.6261 | 1.718637 / 51.17 | element 12 |
| 21 | -165.7976 | 0.1 | air |  |
| 22 | 31.4873 | 4.5489 | 1.49782 / 82.52 | element 13 |
| 23 | -151.4615 | 2 | 1.85026 / 32.35 | element 14 |
| 24 | 34.3531 | 14.215 | air |  |
| 25 | infinity | 2 | air |  |
| 26 | 98.7847 | 3.6116 | 1.775455 / 23.76 | element 15 |
| 27 | -36.5164 | 1.6 | 1.696797 / 55.52 | element 16 |
| 28 | 57.3439 | 2.5204 | air |  |
| 29 | -222.2566 | 1.6 | 1.841287 / 29.7 | element 17 |
| 30 | 45.4216 | 1.7957 | air |  |
| 31 | infinity | 1.5 | air |  |
| 32 | 55.9523 | 3.9 | 1.512753 / 64.87 | element 18 |
| 33 | -95.7605 | 0.1 | air |  |
| 34 | 70.3942 | 3.9 | 1.512367 / 64.95 | element 19 |
| 35 | -128.2012 | 5 | air |  |
| 36 | -32.2481 | 1.9 | 1.800999 / 34.96 | element 20 |
| 37 | -48.1025 | 52.859469 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 71.4 | mm | 0.286 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 52.8 | mm | 0.211 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 17.23 deg | 21.6 | mm | 0.432 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
