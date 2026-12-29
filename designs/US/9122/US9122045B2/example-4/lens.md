# Zoom lens, 14 elements, 1 to 1.7 mm, f/1.6

- lens: US9122045B2/example-4
- source: US9122045B2
- example: Example 4, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.7
- f_number: 1.6
- half_field_deg: 26
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM CORPORATION from the patent "Projection zoom lens and projection type
display device". It has 14 elements and 2 aspheric surfaces. The focal length is 1 to 1.7 mm at
f/1.6, with a half field of 26 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d12 | d14 | d23 | d27 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.6 | 26 | 1.138 | 0.658 | 0.515 | 0.18 | 0.018 | -0.006573 |
| 2 | 1.37 | 1.73 | 19.4 | 0.579 | 0.544 | 0.396 | 0.591 | 0.397 | -0.009346 |
| 3 | 1.7 | 2 | 15.8 | 0.348 | 0.072 | 0.552 | 0.867 | 0.665 | -0.010459 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.404 | 0.178 | 1.491 / 57.58 | element 1, asphere |
| 2 | -13.512 | 0.623 | air | asphere |
| 3 | -2.203 | 0.066 | 1.618 / 63.33 | element 2 |
| 4 | 2.067 | d4 | air |  |
| 5 | 8.858 | 0.182 | 1.804 / 46.57 | element 3 |
| 6 | -5.544 | 0.007 | air |  |
| 7 | 2.664 | 0.322 | 1.7205 / 34.71 | element 4 |
| 8 | -3.216 | 0.062 | 1.8 / 29.84 | element 5 |
| 9 | 58.639 | d9 | air |  |
| 10 | 3.217 | 0.353 | 1.618 / 63.33 | element 6 |
| 11 | -1.569 | 0.057 | 1.5673 / 42.82 | element 7 |
| 12 | 3.697 | d12 | air |  |
| 13 | 2.022 | 0.157 | 1.804 / 46.57 | element 8 |
| 14 | 28.437 | d14 | air |  |
| 15 | -2.739 | 0.05 | 1.6477 / 33.79 | element 9 |
| 16 | 1.222 | 0.102 | air |  |
| 17 | -6.101 | 0.106 | 1.8044 / 39.59 | element 10 |
| 18 | -1.811 | 0.064 | air |  |
| 19 | -0.882 | 0.055 | 1.7552 / 27.51 | element 11 |
| 20 | 1.934 | 0.307 | 1.6968 / 55.53 | element 12 |
| 21 | -1.348 | 0.223 | air |  |
| 22 | 16.067 | 0.194 | 1.8 / 29.84 | element 13 |
| 23 | -2.383 | d23 | air |  |
| 24 | 2.27 | 0.276 | 1.497 / 81.61 | element 14 |
| 25 | -3.244 | 0.572 | air |  |
| 26 | infinity | 1.035 | 1.5163 / 64.14 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.53673 | 3.0573E-01 | 5.093E-01 | -1.70481E+00 | 1.22061E+00 | 2.49676E+00 | -6.89944E+00 | 5.02017E+00 |
| 2 | 170.33557 | 2.9874E-01 | 5.2741E-01 | -1.69981E+00 | -5.2628E-01 | 1.41323E+01 | -3.68391E+01 | 3.38722E+01 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|
| 1 | 5.0587E+00 | -1.14835E+01 | 4.99802E+00 | 4.12709E+00 | -4.7236E+00 | 1.31406E+00 |
| 2 | 1.99925E+01 | -5.8689E+01 | 7.87608E+00 | 6.36347E+01 | -5.911E+01 | 1.68383E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 1.37 | mm | 0.006 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 1.7 | mm | 0.051 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  conic constants.
- Field: the plots of the patent are labelled up to these angles.
- Aperture: the plots of the patent are labelled with these F-numbers.
