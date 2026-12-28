# Zoom lens, 10 elements, 1 to 5.18 mm, f/3.42 to 5.26

- lens: US7920332B2/example-3
- source: US7920332B2
- example: Numerical Example 3, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 5.18
- f_number: 3.42 to 5.26
- half_field_deg: 38.22 to 7.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Variable-focal-length lens system and imaging
apparatus". It has 10 elements and 4 aspheric surfaces. The focal length is 1 to 5.18 mm at f/3.42
to 5.26, with a half field of 38.22 to 7.95 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d13 | d16 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 3.42 | 38.22 | 0.078 | 1.517 | 0.906 | 0.569 | 0.621 | 0.135755 |
| 2 | 2.23 | 4.4 | 18.285 | 1.029 | 0.71 | 1.173 | 1.294 | 0.436 | 0.135002 |
| 3 | 5.18 | 5.26 | 7.945 | 1.98 | 0.024 | 1.666 | 1.578 | 0.345 | 0.133732 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.0469 | 0.136 | 1.92286 / 20.8 | element 1 |
| 2 | 1.8692 | 0.649 | 1.835 / 42.98 | element 2 |
| 3 | 11.4399 | d3 | air |  |
| 4 | 4.9827 | 0.136 | 1.883 / 40.8 | element 3 |
| 5 | 0.8774 | 0.363 | air | asphere |
| 6 | -5.0344 | 0.097 | 1.755 / 52.3 | element 4 |
| 7 | 1.7476 | 0.106 | air |  |
| 8 | 1.9185 | 0.203 | 1.92286 / 20.8 | element 5 |
| 9 | 10.8811 | d9 | air |  |
| 10 | infinity | 0.389 | air | stop |
| 11 | 1.6133 | 0.474 | 1.61756 / 63.37 | element 6, asphere |
| 12 | -0.7767 | 0.097 | 1.5586 / 45.2 | element 7 |
| 13 | -2.7909 | d13 | air |  |
| 14 | -2.7184 | 0.256 | 1.883 / 40.8 | element 8 |
| 15 | -1.0095 | 0.087 | 1.84666 / 23.83 | element 9 |
| 16 | -6.5322 | d16 | air | asphere |
| 17 | 19.4175 | 0.352 | 1.618 / 63.39 | element 10, asphere |
| 18 | -2.023 | d18 | air |  |
| 19 | infinity | 0.161 | 1.51633 / 64.2 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0.2358 | -3.62278E-02 | -1.7137E-01 | 3.61696E-01 | -9.26748E-01 |
| 11 | -2.1529 | -1.97512E-02 | -7.1741E-03 | -1.08141E-01 | 0 |
| 16 | 0 | 1.20955E-01 | 7.80125E-02 | -3.96449E-02 | 0 |
| 17 | 0 | 1.2275E-02 | 3.7107E-03 | -1.16457E-02 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.136 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 2.23 | mm | 0.00892 | printed | TABLE-US-00009 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.136 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 5.18 | mm | 0.0207 | printed | TABLE-US-00009 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.136 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  aspheric terms.
