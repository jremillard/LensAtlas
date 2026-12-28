# Zoom lens, 8 elements, 3.238 to 9.3 mm, f/2.79 to 4.33

- lens: USRE39899E/example-3
- source: USRE39899E
- example: Example 3, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.238 to 9.3
- f_number: 2.79 to 4.33
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image pickup system". It has 8 elements and 3
aspheric surfaces. The focal length is 3.238 to 9.3 mm at f/2.79 to 4.33. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d7 | d8 | d14 | d16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.238 | 2.79 | not given | 0.68 | 4.85 | 3.32 | 1.22 | 3.045558 |
| 2 | 5.605 | 3.35 | not given | 3.22 | 2.31 | 2.13 | 2.01 | 3.440058 |
| 3 | 9.3 | 4.33 | not given | 4.76 | 0.76 | 0.55 | 2.63 | 4.405933 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.229 | 0.71 | 1.84666 / 23.78 | element 1 |
| 2 | 8.678 | 1.82 | 1.60311 / 60.64 | element 2 |
| 3 | -4524.933 | d3 | air |  |
| 4 | -44.964 | 0.49 | 1.7725 / 49.6 | element 3 |
| 5 | 2.859 | 1.07 | air |  |
| 6 | 10.754 | 1.04 | 1.80518 / 25.42 | element 4 |
| 7 | infinity | d7 | air | asphere |
| 8 | infinity | d8 | air | stop |
| 9 | 4.318 | 1.55 | 1.58913 / 61.18 | element 5, asphere |
| 10 | -13.012 | 0.09 | air |  |
| 11 | 4.72 | 1.16 | 1.72916 / 54.68 | element 6 |
| 12 | 30.878 | 0.09 | air |  |
| 13 | 8.26 | 0.41 | 1.84666 / 23.78 | element 7 |
| 14 | 2.4 | d14 | air |  |
| 15 | 5.989 | 1.03 | 1.58913 / 61.14 | element 8, asphere |
| 16 | 666.49 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | -2.85671E-03 | -5.00585E-06 | -4.55482E-05 | 1.15287E-06 |
| 9 | -0.218 | -2.5305E-03 | -3.22409E-05 | 1.054E-05 | -1.24302E-06 |
| 15 | 0 | -1.11182E-03 | 2.52212E-04 | -6.19443E-05 | 1.11194E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.238 | mm | 0.013 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 5.605 | mm | 0.0224 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 9.3 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Image height 2 mm at position 1: no field angle is given for it.
- Image height 2 mm at position 2: no field angle is given for it.
- Image height 2 mm at position 3: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height, aspheric terms.
