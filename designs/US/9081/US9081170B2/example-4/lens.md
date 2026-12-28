# Zoom lens, 13 elements, 3.75 to 45 mm, f/1.8 to 3

- lens: US9081170B2/example-4
- source: US9081170B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.75 to 45
- f_number: 1.8 to 3
- half_field_deg: 38.81 to 3.82
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 13 elements and 3 aspheric surfaces. The focal length is 3.75 to 45 mm
at f/1.8 to 3, with a half field of 38.81 to 3.82 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d18 | d22 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 3.75 | 1.8 | 38.81 | 0.75 | 21.83 | 6.76 | 1.6 | 4.9 | 4.55 |
| 2 | 14.07 | 2.75 | 12.12 | 12.73 | 7.34 | 2.49 | 5.87 | 5.06 | 4.39 |
| 3 | 45 | 3 | 3.82 | 23.92 | 2.25 | 1.7 | 6.65 | 4.77 | 4.68 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.679 | 0.9 | 1.92286 / 20.9 | element 1 |
| 2 | 32.364 | 3.42 | 1.59282 / 68.6 | element 2 |
| 3 | -1198.75 | 0.18 | air |  |
| 4 | 26.548 | 2.48 | 1.7725 / 49.6 | element 3 |
| 5 | 72.332 | d5 | air |  |
| 6 | 67.196 | 0.6 | 1.85135 / 40.1 | element 4 |
| 7 | 6.488 | 3.22 | air | asphere |
| 8 | -13.939 | 0.5 | 1.883 / 40.8 | element 5 |
| 9 | 25.262 | 0.4 | air |  |
| 10 | 17.165 | 1.62 | 2.04731 / 15.8 | element 6 |
| 11 | -1588.927 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 9.795 | 3.84 | 1.55332 / 71.7 | element 7, asphere |
| 14 | -22.937 | 1.33 | air | asphere |
| 15 | 49.982 | 0.55 | 1.76182 / 26.5 | element 8 |
| 16 | 9.853 | 0.48 | air |  |
| 17 | 12.934 | 2.63 | 1.59282 / 68.6 | element 9 |
| 18 | -12.837 | d18 | air |  |
| 19 | -26.886 | 0.97 | 1.96245 / 17.2 | element 10 |
| 20 | -13.245 | 0.1 | air |  |
| 21 | -14.627 | 0.6 | 1.804 / 46.6 | element 11 |
| 22 | 11.058 | d22 | air |  |
| 23 | 10.558 | 0.5 | 1.96245 / 17.2 | element 12 |
| 24 | 6.917 | 3.29 | 1.7725 / 49.6 | element 13 |
| 25 | -75.991 | d25 | air |  |
| 26 | infinity | 2 | 1.51633 / 64.1 |  |
| 27 | infinity | 0.52 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | 0.322337 | -1.29267E-04 | 1.54065E-06 | -1.79787E-07 |
| 13 | -0.189087 | -8.84695E-05 | 1.78953E-06 | -1.40266E-08 |
| 14 | 6.92897 | 3.8531E-04 | 1.84798E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.75 | mm | 0.015 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.39 | mm | 0.0256 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.81 deg, position 1 | 2.55 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 14.07 | mm | 0.0563 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 6.23 | mm | 0.0249 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 45 | mm | 0.18 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.52 | mm | 0.0261 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
