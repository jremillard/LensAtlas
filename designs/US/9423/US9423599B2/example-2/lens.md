# Zoom lens, 9 elements, 1 to 1.5 mm

- lens: US9423599B2/example-2
- source: US9423599B2
- example: Example 2, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 1 to 1.5
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Projection zoom lens and projection type
display device". It has 9 elements and 2 aspheric surfaces. The focal length is 1 to 1.5 mm. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at a distance of 151.073 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the last thickness is the calculated paraxial image of the object.

| position | focal length | F-number | half field (deg) | d4 | d8 | d18 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | not given | not given | 1.531 | 0.074 | 1.495 | -0.000894 |
| 2 | 1.28 | not given | not given | 0.799 | 0.127 | 1.696 | -0.001951 |
| 3 | 1.5 | not given | not given | 0.417 | 0.178 | 1.834 | -0.000593 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.576 | 0.213 | 1.491 / 57.58 | element 1, asphere |
| 2 | -4.159 | 0.377 | air | asphere |
| 3 | -7.516 | 0.073 | 1.4875 / 70.23 | element 2 |
| 4 | 1.212 | d4 | air |  |
| 5 | 5.113 | 0.187 | 1.834 / 37.16 | element 3 |
| 6 | -6.425 | 1.111 | air |  |
| 7 | 1.198 | 0.362 | 1.6385 / 55.38 | element 4 |
| 8 | -3.136 | d8 | air |  |
| 9 | -3.178 | 0.051 | 1.7552 / 27.51 | element 5 |
| 10 | 1.054 | 0.03 | air |  |
| 11 | 1.833 | 0.134 | 1.7725 / 49.6 | element 6 |
| 12 | -3.677 | 0.049 | air |  |
| 13 | -1.061 | 0.051 | 1.5317 / 48.84 | element 7 |
| 14 | 2.335 | 0.181 | air |  |
| 15 | -5.593 | 0.124 | 1.6031 / 60.64 | element 8 |
| 16 | -1.362 | 0.009 | air |  |
| 17 | 3.772 | 0.153 | 1.6031 / 60.64 | element 9 |
| 18 | -2.037 | d18 | air |  |
| 19 | infinity | 0.045 | 1.4875 / 70.23 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.59756 | 3.27341E-01 | 2.25163E-01 | -6.77775E-01 | 5.12427E-01 | -2.71038E-01 | 1.88275E-01 | -1.0157E-01 |
| 2 | 12.0165 | 3.68166E-01 | -4.63789E-02 | 5.2767E-01 | -2.54281E+00 | 5.04794E+00 | -5.67991E+00 | 3.03259E+00 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|
| 1 | 2.01266E-01 | -3.50013E-01 | 2.51833E-01 | -5.96811E-02 | -1.12713E-02 | 5.79712E-03 |
| 2 | 3.25382E-01 | -3.78473E-01 | -1.84739E+00 | 2.68859E+00 | -1.57584E+00 | 3.73772E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 1.28 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 1.5 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Image height 0.554 mm at position 1: no field angle is given for it.
- Image height 0.554 mm at position 2: no field angle is given for it.
- Image height 0.554 mm at position 3: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, conic
  constants, distance to the image, object distance.
