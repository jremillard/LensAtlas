# Zoom lens, 11 elements, 4 to 68.21 mm, f/1.85 to 3

- lens: US7589908B2/example-5
- source: US7589908B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4 to 68.21
- f_number: 1.85 to 3
- half_field_deg: 33.83 to 2.25
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 11 elements and 2 aspheric surfaces. The focal length is 4 to 68.21 mm at f/1.85
to 3, with a half field of 33.83 to 2.25 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 4 | 1.85 | 33.83 | 0.7 | 20.46 | 7.61 | 4.65 |
| 2 | 15.08 | 2.7 | 10.08 | 13.26 | 5.84 | 3.11 | 9.15 |
| 3 | 68.21 | 3 | 2.25 | 21.44 | 0.7 | 10.42 | 1.85 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.51 | 1.15 | 1.84666 / 23.9 | element 1 |
| 2 | 23.512 | 4.85 | 1.48749 / 70.2 | element 2 |
| 3 | -135.657 | 0.15 | air |  |
| 4 | 20.748 | 3.05 | 1.7725 / 49.6 | element 3 |
| 5 | 60.159 | d5 | air |  |
| 6 | 57.389 | 0.7 | 1.883 / 40.8 | element 4 |
| 7 | 5.314 | 2.45 | air |  |
| 8 | -22.65 | 0.6 | 1.788 / 47.4 | element 5 |
| 9 | 12.875 | 0.6 | air |  |
| 10 | 10.977 | 1.4 | 1.92286 / 18.9 | element 6 |
| 11 | 76.541 | d11 | air |  |
| 12 | 10.578 | 2.7 | 1.54293 / 70.5 | element 7, asphere |
| 13 | -49.75 | 1.4 | air | asphere |
| 14 | infinity | 2.13 | air | stop |
| 15 | 39.463 | 0.6 | 2.0033 / 28.3 | element 8 |
| 16 | 10.885 | 0.3 | air |  |
| 17 | 19.201 | 1.6 | 1.7725 / 49.6 | element 9 |
| 18 | -37.845 | d18 | air |  |
| 19 | 14.69 | 2 | 1.6516 / 58.5 | element 10 |
| 20 | -10.227 | 0.55 | 1.80809 / 22.8 | element 11 |
| 21 | -21.532 | d21 | air |  |
| 22 | infinity | 2.5 | 1.51633 / 64.1 |  |
| 23 | infinity | 2.09 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | -0.126901 | 1.9301E-05 | -1.43378E-07 | 1.26891E-08 |
| 13 | -3.77645 | 1.74602E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 8.39 | mm | 0.0336 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.83 deg, position 1 | 2.68 | mm | 0.0536 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 15.08 | mm | 0.0603 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 12.89 | mm | 0.0516 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 10.08 deg, position 2 | 2.68 | mm | 0.0536 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 68.21 | mm | 0.273 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.58 | mm | 0.0341 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.25 deg, position 3 | 2.68 | mm | 0.0536 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 2.50719): the printed height is that without distortion.
