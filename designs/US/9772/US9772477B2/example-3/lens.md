# Zoom lens, 12 elements, 1 to 1.2 mm, f/1.51 to 1.72

- lens: US9772477B2/example-3
- source: US9772477B2
- example: Example 3, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.2
- f_number: 1.51 to 1.72
- half_field_deg: 28.8 to 24.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Projection zoom lens and projection type
display device". It has 12 elements and 4 aspheric surfaces. The focal length is 1 to 1.2 mm at
f/1.51 to 1.72, with a half field of 28.8 to 24.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the last thickness is the calculated paraxial image of the object.

| position | focal length | F-number | half field (deg) | d6 | d11 | d13 | d20 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.51 | 28.8 | 0.332 | 0.8339 | 0.0519 | 0.0223 | 0.00019 |
| 2 | 1.13 | 1.62 | 25.7 | 0.1485 | 0.6819 | 0.2348 | 0.1749 | 0.000178 |
| 3 | 1.2 | 1.72 | 24.3 | 0.0679 | 0.5874 | 0.3309 | 0.2539 | 0.000229 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.1975 | 0.0783 | 1.62299 / 58.16 | element 1 |
| 2 | 0.9348 | 0.4395 | air |  |
| 3 | -7.7612 | 0.066 | 1.497 / 81.61 | element 2 |
| 4 | 1.8937 | 0.2395 | air |  |
| 5 | -17.9849 | 0.156 | 1.491 / 57.58 | element 3, asphere |
| 6 | -171.5944 | d6 | air | asphere |
| 7 | 4.1037 | 0.2109 | 1.8061 / 33.27 | element 4 |
| 8 | -7.4694 | 0.0098 | air |  |
| 9 | 2.4263 | 0.4501 | 1.834 / 37.16 | element 5 |
| 10 | -1.6022 | 0.0685 | 1.80518 / 25.42 | element 6 |
| 11 | 121.0502 | d11 | air |  |
| 12 | 1.7765 | 0.1504 | 1.48749 / 70.24 | element 7 |
| 13 | -17.0056 | d13 | air |  |
| 14 | 1.399 | 0.0637 | 1.68893 / 31.08 | element 8, asphere |
| 15 | 0.6822 | 0.3228 | air | asphere |
| 16 | -0.7893 | 0.0543 | 1.72825 / 28.46 | element 9 |
| 17 | 3.569 | 0.3241 | 1.497 / 81.61 | element 10 |
| 18 | -1.0635 | 0.0098 | air |  |
| 19 | 128.9657 | 0.2999 | 1.7725 / 49.6 | element 11 |
| 20 | -1.3701 | d20 | air |  |
| 21 | 4.6732 | 0.2112 | 1.804 / 46.58 | element 12 |
| 22 | -4.1682 | 0.3967 | air |  |
| 23 | infinity | 1.4106 | 1.51633 / 64.14 |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 5 | -337.11973 | 1.2963606E-15 | 1.322438E-01 | -2.4177805E-01 | -1.2486484E+00 | 9.2616621E+00 | -2.072336E+01 | 1.086542E+01 |
| 6 | 42489.5 | 6.0986115E-16 | 1.2202871E-01 | -1.0192507E+00 | 2.8819778E+00 | 8.531965E-01 | -2.9431851E+01 | 8.75105E+01 |
| 14 | 0 | 0 | -1.6735006E+00 | 0 | 4.6336068E+00 | 0 | -1.4149977E+01 | 0 |
| 15 | 0 | 0 | -1.817849E+00 | 0 | 4.9873844E+00 | 0 | -1.800598E+01 | 0 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 5 | 3.9272926E+00 | 6.4657407E+01 | -1.5000771E+02 | 1.7259167E+01 | 2.1683576E+02 | -2.0930027E+02 | 5.7474366E+01 |
| 6 | -1.4072691E+02 | 1.5732756E+02 | -1.1506275E+02 | -2.82709E+01 | 1.8576997E+02 | -1.7485405E+02 | 5.4470982E+01 |
| 14 | 2.0283165E+01 | 0 | 0 | 0 | 0 | 0 | 0 |
| 15 | 2.4756492E+01 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 1.3 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 1.13 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 1.3 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 1.2 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 1.3 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field,
  thicknesses, distance to the image.
