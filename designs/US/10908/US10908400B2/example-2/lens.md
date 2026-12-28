# Zoom lens, 9 elements, 2.25 to 12.05 mm, f/1.44 to 2.58

- lens: US10908400B2/example-2
- source: US10908400B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.25 to 12.05
- f_number: 1.44 to 2.58
- half_field_deg: 40.5 to 7.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens, image pickup apparatus including
the same, and control device for the same". It has 9 elements and 2 aspheric surfaces. The focal
length is 2.25 to 12.05 mm at f/1.44 to 2.58, with a half field of 40.5 to 7.4 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d10 | d11 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 2.25 | 1.44 | 40.5 | 0.93 | 9.93 | 5.51 | 2.61 |
| 2 | 7.38 | 2.01 | 12 | 8.4 | 2.46 | 3.25 | 4.86 |
| 3 | 12.05 | 2.58 | 7.4 | 9.37 | 1.5 | 1 | 7.12 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.479 | 4.06 | 1.7725 / 49.6 | element 1 |
| 2 | -177.794 | 0.6 | 1.95906 / 17.5 | element 2 |
| 3 | 122.91 | d3 | air |  |
| 4 | 123.06 | 0.4 | 2.001 / 29.1 | element 3 |
| 5 | 4.45 | 2.54 | air |  |
| 6 | -12.523 | 0.35 | 1.91082 / 35.3 | element 4 |
| 7 | 143.825 | 0.15 | air |  |
| 8 | 12.891 | 1.6 | 1.95906 / 17.5 | element 5 |
| 9 | -21.209 | 0.4 | 1.83481 / 42.7 | element 6 |
| 10 | 61.424 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 4.293 | 2.05 | 1.76802 / 49.2 | element 7, asphere |
| 13 | -54.59 | 0.52 | air | asphere |
| 14 | 6.491 | 0.4 | 1.95906 / 17.5 | element 8 |
| 15 | 3.232 | 0.75 | air |  |
| 16 | 8.442 | 1.31 | 1.48749 / 70.2 | element 9 |
| 17 | -12.106 | d17 | air |  |
| 18 | infinity | 1.1 | 1.51 / 60 |  |
| 19 | infinity | 1.79 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 12 | 0 | -1.21833E-03 | -1.82858E-05 | -3.28373E-06 | 1.59061E-07 | -1.5262E-08 |
| 13 | 0 | 7.27797E-04 | -7.71658E-06 | -5.5971E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.25 | mm | 0.009 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.13 | mm | 0.0205 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.5 deg, position 1 | 1.58 | mm | 0.0316 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 7.38 | mm | 0.0295 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 7.38 | mm | 0.0295 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 12.05 | mm | 0.0482 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 9.64 | mm | 0.0386 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
