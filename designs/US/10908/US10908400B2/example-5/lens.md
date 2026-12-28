# Zoom lens, 9 elements, 2.24 to 11.32 mm, f/1.44 to 2.57

- lens: US10908400B2/example-5
- source: US10908400B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.24 to 11.32
- f_number: 1.44 to 2.57
- half_field_deg: 40.9 to 7.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens, image pickup apparatus including
the same, and control device for the same". It has 9 elements and 2 aspheric surfaces. The focal
length is 2.24 to 11.32 mm at f/1.44 to 2.57, with a half field of 40.9 to 7.9 degrees. The table
gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d9 | d10 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 2.24 | 1.44 | 40.9 | 1.45 | 9.97 | 7.14 | 1.59 |
| 2 | 7.19 | 1.99 | 12.3 | 9.91 | 1.5 | 4.2 | 4.52 |
| 3 | 11.32 | 2.57 | 7.9 | 10.28 | 1.14 | 1.27 | 7.46 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.95 | 3.47 | 1.7725 / 49.6 | element 1 |
| 2 | -71.297 | 0.7 | 1.95906 / 17.5 | element 2 |
| 3 | -739.279 | d3 | air |  |
| 4 | -79.464 | 0.4 | 1.91082 / 35.3 | element 3 |
| 5 | 4.712 | 2.02 | air |  |
| 6 | -11.253 | 0.35 | 1.74594 / 51.7 | element 4 |
| 7 | 27.212 | 0.39 | air |  |
| 8 | 13.815 | 1.08 | 1.95906 / 17.5 | element 5 |
| 9 | -82.72 | d9 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | 4.809 | 2.78 | 1.55332 / 71.7 | element 6, asphere |
| 12 | -12.538 | 0.15 | air | asphere |
| 13 | 5.611 | 2.01 | 1.49222 / 72.7 | element 7 |
| 14 | -30.351 | 0.35 | 1.98593 / 30.4 | element 8 |
| 15 | 3.583 | 0.86 | air |  |
| 16 | 5.802 | 1.71 | 1.62894 / 59.2 | element 9 |
| 17 | -11.595 | d17 | air |  |
| 18 | infinity | 1.1 | 1.51633 / 64.1 |  |
| 19 | infinity | 1.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 11 | 0 | -9.59138E-04 | -2.19822E-05 | 8.83253E-07 | -1.1495E-07 | 1.31146E-09 |
| 12 | 0 | 7.23489E-04 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.24 | mm | 0.00896 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.12 | mm | 0.0165 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.9 deg, position 1 | 1.58 | mm | 0.0316 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 7.19 | mm | 0.0288 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 7.05 | mm | 0.0282 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 11.32 | mm | 0.0453 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 9.99 | mm | 0.04 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
