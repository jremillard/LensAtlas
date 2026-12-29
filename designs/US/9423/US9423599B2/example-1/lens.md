# Zoom lens, 8 elements, 1 to 1.5 mm

- lens: US9423599B2/example-1
- source: US9423599B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 8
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
display device". It has 8 elements and 2 aspheric surfaces. The focal length is 1 to 1.5 mm. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at a distance of 151.087 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the last thickness is the calculated paraxial image of the object.

| position | focal length | F-number | half field (deg) | d4 | d8 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | not given | not given | 1.549 | 0.08 | 1.495 | -0.000948 |
| 2 | 1.28 | not given | not given | 0.816 | 0.148 | 1.694 | -0.002859 |
| 3 | 1.5 | not given | not given | 0.434 | 0.216 | 1.823 | -0.001773 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.312 | 0.213 | 1.491 / 57.58 | element 1, asphere |
| 2 | -3.458 | 0.362 | air | asphere |
| 3 | -7.513 | 0.073 | 1.4875 / 70.23 | element 2 |
| 4 | 1.173 | d4 | air |  |
| 5 | 5.84 | 0.19 | 1.834 / 37.16 | element 3 |
| 6 | -5.738 | 1.146 | air |  |
| 7 | 1.428 | 0.538 | 1.623 / 58.16 | element 4 |
| 8 | -2.334 | d8 | air |  |
| 9 | -1.89 | 0.2 | 1.7847 / 25.68 | element 5 |
| 10 | 1.263 | 0.084 | air |  |
| 11 | 5.783 | 0.144 | 1.7725 / 49.6 | element 6 |
| 12 | -1.419 | 0.031 | air |  |
| 13 | -0.911 | 0.051 | 1.5174 / 52.43 | element 7 |
| 14 | -4.543 | 0.107 | air |  |
| 15 | 9.5 | 0.155 | 1.788 / 47.37 | element 8 |
| 16 | -1.474 | d16 | air |  |
| 17 | infinity | 0.045 | 1.4875 / 70.23 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1.06332 | 3.54561E-01 | 6.86894E-02 | -3.01529E-01 | 1.5646E-01 | -1.76066E-01 | 2.62163E-01 | -1.63045E-01 |
| 2 | 8.15026 | 3.6683E-01 | -6.70658E-02 | 4.5777E-01 | -2.21829E+00 | 4.87527E+00 | -5.98302E+00 | 3.20363E+00 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|
| 1 | 2.27693E-01 | -3.68179E-01 | 2.757E-01 | -7.82331E-02 | -1.00532E-02 | 8.84619E-03 |
| 2 | 5.95662E-01 | -6.12832E-01 | -1.67411E+00 | 2.49287E+00 | -1.5417E+00 | 4.1166E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 1.28 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 1.5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Image height 0.555 mm at position 1: no field angle is given for it.
- Image height 0.555 mm at position 2: no field angle is given for it.
- Image height 0.555 mm at position 3: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, conic
  constants, distance to the image, aspheric terms, object distance.
