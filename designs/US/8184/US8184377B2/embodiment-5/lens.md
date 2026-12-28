# Zoom lens, 12 elements, 5.15 to 103 mm, f/2.87 to 3.91

- lens: US8184377B2/embodiment-5
- source: US8184377B2
- example: Numerical Embodiment 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 5.15 to 103
- f_number: 2.87 to 3.91
- half_field_deg: 37.9 to 2.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 12 elements and 3 aspheric surfaces. The focal length is 5.15 to 103 mm
at f/2.87 to 3.91, with a half field of 37.9 to 2.15 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d19 | d21 | d24 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.15 | 2.87 | 37.9 | 0.78 | 33.2 | 11.86 | 1.26 | 16.73 | 7.47 |
| 2 | 8.13 | 3.11 | 26.3 | 8.42 | 15.64 | 14.79 | 3.97 | 14.48 | 7.01 |
| 3 | 23.07 | 3.3 | 9.49 | 36.61 | 4.89 | 10.33 | 9.01 | 8.65 | 7.8 |
| 4 | 103 | 3.91 | 2.15 | 59.17 | 1.62 | 1.57 | 10.99 | 7.17 | 7.3 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 88.862 | 1.3 | 1.90366 / 31.3 | element 1 |
| 2 | 50.706 | 6.58 | 1.43387 / 95.1 | element 2 |
| 3 | -294.7 | 0.18 | air |  |
| 4 | 46.692 | 4.6 | 1.60311 / 60.6 | element 3 |
| 5 | 201.469 | d5 | air |  |
| 6 | 209.273 | 0.65 | 1.91082 / 35.3 | element 4 |
| 7 | 8.482 | 3.68 | air |  |
| 8 | -39.316 | 0.5 | 1.83481 / 42.7 | element 5 |
| 9 | 24.823 | 0.56 | air |  |
| 10 | 20.991 | 1.97 | 2.00178 / 19.3 | element 6 |
| 11 | -276.414 | d11 | air | asphere |
| 12 | infinity | d12 | air | stop |
| 13 | 12.722 | 2.15 | 1.58313 / 59.4 | element 7, asphere |
| 14 | -42.406 | 3.73 | air | asphere |
| 15 | 37.545 | 0.6 | 2.00069 / 25.5 | element 8 |
| 16 | 11.693 | 0.3 | air |  |
| 17 | 14.132 | 1.91 | 1.51742 / 52.4 | element 9 |
| 18 | -16.875 | 0.3 | air |  |
| 19 | infinity | d19 | air |  |
| 20 | -165.497 | 0.55 | 1.59282 / 68.6 | element 10 |
| 21 | 12.483 | d21 | air |  |
| 22 | 14.63 | 3.28 | 1.6968 / 55.5 | element 11 |
| 23 | -20.789 | 0.5 | 1.94595 / 18 | element 12 |
| 24 | -41.827 | d24 | air |  |
| 25 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 26 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | -600.511 | -3.47482E-05 | -2.10099E-07 | 0 | 0 |
| 13 | 2.30042 | -1.82916E-04 | -2.13114E-06 | -1.06313E-08 | -1.07559E-09 |
| 14 | -10.0023 | 6.90199E-05 | -3.08796E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.15 | mm | 0.0206 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 8.5 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.9 deg, position 1 | 3.49 | mm | 0.0698 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 8.13 | mm | 0.0325 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 8.04 | mm | 0.0322 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 23.07 | mm | 0.0923 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 8.83 | mm | 0.0353 | printed | TABLE-US-00005 or the text next to it |
| f_4 | focal length | position 4 | 103 | mm | 0.412 | printed | TABLE-US-00005 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 8.33 | mm | 0.0515 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
