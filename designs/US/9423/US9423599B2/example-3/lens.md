# Zoom lens, 8 elements, 1 to 1.5 mm

- lens: US9423599B2/example-3
- source: US9423599B2
- example: Example 3, TABLE-US-00007 in text.md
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

- Object at a distance of 151.121 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the last thickness is the calculated paraxial image of the object.

| position | focal length | F-number | half field (deg) | d4 | d6 | d8 | d16 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | not given | not given | 1.331 | 1.263 | 0.12 | 1.542 | -0.000294 |
| 2 | 1.28 | not given | not given | 0.7 | 1.181 | 0.226 | 1.745 | -0.000107 |
| 3 | 1.5 | not given | not given | 0.406 | 1.087 | 0.33 | 1.861 | -0.000356 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.279 | 0.213 | 1.491 / 57.58 | element 1, asphere |
| 2 | -3.503 | 0.391 | air | asphere |
| 3 | -5.351 | 0.072 | 1.5182 / 58.9 | element 2 |
| 4 | 1.174 | d4 | air |  |
| 5 | 5.397 | 0.2 | 1.8061 / 33.27 | element 3 |
| 6 | -5.715 | d6 | air |  |
| 7 | 1.529 | 0.474 | 1.6031 / 60.64 | element 4 |
| 8 | -2.683 | d8 | air |  |
| 9 | -2.12 | 0.427 | 1.8052 / 25.42 | element 5 |
| 10 | 1.402 | 0.035 | air |  |
| 11 | 3.351 | 0.235 | 1.7725 / 49.6 | element 6 |
| 12 | -1.535 | 0.036 | air |  |
| 13 | -0.961 | 0.051 | 1.5174 / 52.43 | element 7 |
| 14 | -6.085 | 0.045 | air |  |
| 15 | 7.437 | 0.151 | 1.804 / 46.57 | element 8 |
| 16 | -1.616 | d16 | air |  |
| 17 | infinity | 0.045 | 1.4875 / 70.23 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1.54049 | 4.75727E-01 | -1.99969E-01 | -5.38928E-02 | -7.86746E-01 | 4.49106E+00 | -1.00058E+01 | 1.07652E+01 |
| 2 | 8.64671 | 5.12733E-01 | -6.04845E-01 | 1.5721E+00 | -4.27439E+00 | 8.10877E+00 | -7.61819E+00 | -1.4115E+00 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|
| 1 | -3.89912E+00 | -2.49846E+00 | 2.09963E+00 | 6.82327E-01 | -1.08338E+00 | 2.9481E-01 |
| 2 | 7.04929E+00 | 5.9735E+00 | -2.5323E+01 | 2.72182E+01 | -1.37199E+01 | 2.83986E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 1.28 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 1.5 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |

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
  constants, distance to the image, object distance.
