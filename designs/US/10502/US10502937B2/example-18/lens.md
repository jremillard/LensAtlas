# Zoom lens, 13 elements, 3.9 to 57.28 mm, f/1.62 to 3.53

- lens: US10502937B2/example-18
- source: US10502937B2
- example: Example 18, TABLE-US-00029 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.9 to 57.28
- f_number: 1.62 to 3.53
- half_field_deg: 44.49 to 3.48
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Variable magnification optical system and image
pickup apparatus using the same". It has 13 elements and 8 aspheric surfaces. The focal length is
3.9 to 57.28 mm at f/1.62 to 3.53, with a half field of 44.49 to 3.48 degrees. The table gives 3
positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.9 | 1.62 | 44.49 | 0.6 | 42.39 | 10.56 | 3.06 | 8.51 |
| 2 | 14.94 | 2.65 | 13.13 | 24.79 | 18.2 | 2.42 | 7.46 | 12.25 |
| 3 | 57.28 | 3.53 | 3.485 | 41.72 | 1.27 | 1.2 | 14.26 | 6.68 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 85.19 | 1.6 | 2.001 / 29.13 | element 1 |
| 2 | 39.861 | 9.65 | 1.6516 / 58.55 | element 2 |
| 3 | 455.716 | 0.25 | air |  |
| 4 | 38.804 | 5.65 | 1.72916 / 54.68 | element 3 |
| 5 | 117.303 | d5 | air |  |
| 6 | 104.067 | 1 | 1.7725 / 49.6 | element 4 |
| 7 | 9.697 | 6.5 | air |  |
| 8 | -20.736 | 0.8 | 1.8208 / 42.71 | element 5, asphere |
| 9 | 22.32 | 3.2 | air | asphere |
| 10 | 60.66 | 4.48 | 1.85478 / 24.8 | element 6 |
| 11 | -40.377 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 20.221 | 5.15 | 1.80625 / 40.91 | element 7, asphere |
| 14 | -515.025 | 2.29 | air | asphere |
| 15 | 17.033 | 1.08 | 1.92119 / 23.96 | element 8 |
| 16 | 9.676 | 4.3 | 1.43875 / 94.66 | element 9 |
| 17 | -28.538 | d17 | air |  |
| 18 | -24.441 | 1 | 1.53071 / 55.69 | element 10, asphere |
| 19 | 14.433 | d19 | air | asphere |
| 20 | 20.095 | 5 | 1.53071 / 55.69 | element 11, asphere |
| 21 | -20.556 | 1.18 | air | asphere |
| 22 | 22.434 | 0.96 | 1.85478 / 24.8 | element 12 |
| 23 | 7.755 | 4.2 | 1.6779 / 55.34 | element 13 |
| 24 | -47.865 | 1.9 | air |  |
| 25 | infinity | 1.66 | 1.51633 / 64.14 |  |
| 26 | infinity | 1.1 | air |  |
| 27 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 28 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | 7.05088E-05 | -9.89939E-07 | 5.39911E-09 | -2.86165E-11 |
| 9 | 0 | -1.55537E-05 | -9.45234E-07 | 5.80775E-09 | -1.24163E-11 |
| 13 | 0 | 1.08488E-05 | 7.95359E-08 | 0 | 0 |
| 14 | 0 | 4.20909E-05 | 3.88176E-08 | 0 | 0 |
| 18 | 0 | -1.55872E-04 | 7.168E-07 | 0 | 0 |
| 19 | 0 | -2.22811E-04 | -4.00081E-07 | 0 | 0 |
| 20 | 0 | 4.41342E-05 | 5.95755E-07 | 0 | 0 |
| 21 | 0 | 1.82459E-04 | 6.24812E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.9 | mm | 0.051 | printed | TABLE-US-00029 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 44.49 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00029 or the text next to it |
| f_2 | focal length | position 2 | 14.94 | mm | 0.0598 | printed | TABLE-US-00029 or the text next to it |
| f_3 | focal length | position 3 | 57.28 | mm | 0.229 | printed | TABLE-US-00029 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
