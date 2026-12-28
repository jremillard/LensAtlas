# Telephoto lens, 17 elements, 389.546 mm, f/4.13

- lens: US12379572B2/example-3
- source: US12379572B2
- example: Example 3, TABLE-US-00005 in text.md
- type: telephoto lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 389.546
- f_number: 4.13
- half_field_deg: 2.08
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 17 elements with spherical surfaces only. The focal length is 389.546 mm at f/4.13, with a half
field of 2.08 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 22.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.08 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 211.53862 | 7.252 | 1.48749 / 70.44 | element 1 |
| 2 | infinity | 62.259 | air |  |
| 3 | 267.95082 | 4.604 | 1.48749 / 70.39 | element 2 |
| 4 | infinity | 41.063 | air |  |
| 5 | 89.23689 | 8.709 | 1.4139 / 100.82 | element 3 |
| 6 | -509.58801 | 1.66 | 1.7495 / 35.33 | element 4 |
| 7 | 281.07811 | 12.551 | air |  |
| 8 | 37.66525 | 6.363 | 1.437 / 95.12 | element 5 |
| 9 | 60.51525 | 1.683 | 1.65412 / 39.68 | element 6 |
| 10 | 35.33891 | 9.162 | air |  |
| 11 | -307.46615 | 1.642 | 1.7888 / 28.43 | element 7 |
| 12 | 148.23359 | 4.542 | 1.92286 / 20.88 | element 8 |
| 13 | 14573.41616 | 33.1 | air |  |
| 14 | 68.61172 | 3.608 | 1.48749 / 70.44 | element 9 |
| 15 | infinity | 10.083 | air |  |
| 16 | 76.92864 | 2.678 | 1.86966 / 20.02 | element 10 |
| 17 | -1611.45996 | 0.81 | 1.7495 / 35.33 | element 11 |
| 18 | 37.09489 | 12.725 | air |  |
| 19 | 78.99797 | 1.185 | 1.92119 / 23.96 | element 12 |
| 20 | 35.62936 | 2.65 | 1.497 / 81.61 | element 13 |
| 21 | 165.61393 | 1.575 | air |  |
| 22 | infinity | 11.18 | air | stop |
| 23 | 145.67577 | 2.958 | 1.80518 / 25.46 | element 14 |
| 24 | -36.90503 | 1.681 | 1.8061 / 40.73 | element 15 |
| 25 | 50.7312 | 1.86 | air |  |
| 26 | -100.21107 | 1 | 1.92286 / 20.88 | element 16 |
| 27 | -338.45893 | 28.009 | air |  |
| 28 | 99.93459 | 3.631 | 1.8707 / 40.73 | element 17 |
| 29 | -130.80965 | 49.849 | air |  |
| 30 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 31 | infinity | 2.351 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 389.546 | mm | 1.56 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 54.074 | mm | 0.216 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent. Something stays unclear, see below.
- Table 6 prints 2ω = 4.6° but Table 11 prints ω = 2.08°; the half field follows Table 11.
