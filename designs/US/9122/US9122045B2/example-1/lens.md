# Zoom lens, 15 elements, 1 to 1.7 mm, f/1.6

- lens: US9122045B2/example-1
- source: US9122045B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.7
- f_number: 1.6
- half_field_deg: 25.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM CORPORATION from the patent "Projection zoom lens and projection type
display device". It has 15 elements and 2 aspheric surfaces. The focal length is 1 to 1.7 mm at
f/1.6, with a half field of 25.7 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d16 | d25 | d29 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.6 | 25.7 | 1.027 | 1.172 | 0.205 | 0.162 | 0.018 | -0.00551 |
| 2 | 1.37 | 1.72 | 19.3 | 0.416 | 0.95 | 0.137 | 0.723 | 0.355 | -0.007979 |
| 3 | 1.7 | 1.99 | 15.7 | 0.165 | 0.447 | 0.297 | 1.117 | 0.554 | -0.010427 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.73 | 0.175 | 1.491 / 57.58 | element 1, asphere |
| 2 | -2.589 | 0.054 | air | asphere |
| 3 | 2.505 | 0.1 | 1.6204 / 60.29 | element 2 |
| 4 | 1.172 | 0.526 | air |  |
| 5 | -1.915 | 0.066 | 1.497 / 81.61 | element 3 |
| 6 | 3.935 | d6 | air |  |
| 7 | 4.374 | 0.222 | 1.8061 / 33.27 | element 4 |
| 8 | -7.812 | 0.007 | air |  |
| 9 | 3.256 | 0.349 | 1.834 / 37.16 | element 5 |
| 10 | -2.725 | 0.062 | 1.8467 / 23.78 | element 6 |
| 11 | 21.7 | d11 | air |  |
| 12 | -2.395 | 0.057 | 1.5955 / 39.24 | element 7 |
| 13 | 2.314 | 0.282 | 1.6968 / 55.53 | element 8 |
| 14 | -2.532 | d14 | air |  |
| 15 | 2.063 | 0.146 | 1.7015 / 41.24 | element 9 |
| 16 | 10.425 | d16 | air |  |
| 17 | -2.378 | 0.115 | 1.7174 / 29.52 | element 10 |
| 18 | 1.499 | 0.085 | air |  |
| 19 | -19.407 | 0.115 | 1.7725 / 49.6 | element 11 |
| 20 | -2.023 | 0.068 | air |  |
| 21 | -0.93 | 0.105 | 1.6541 / 39.68 | element 12 |
| 22 | 2.226 | 0.357 | 1.618 / 63.33 | element 13 |
| 23 | -1.364 | 0.201 | air |  |
| 24 | 7.142 | 0.193 | 1.7859 / 44.2 | element 14 |
| 25 | -3.143 | d25 | air |  |
| 26 | 2.269 | 0.267 | 1.497 / 81.61 | element 15 |
| 27 | -3.972 | 0.648 | air |  |
| 28 | infinity | 1.034 | 1.5163 / 64.14 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.46131 | 3.087E-02 | 8.0117E-01 | -2.09194E+00 | 2.5139E+00 | -1.35907E+00 | -1.2616E-01 | 6.4962E-01 |
| 2 | -69.22073 | -4.7466E-01 | 7.0697E-01 | 2.1811E+00 | -8.45358E+00 | 1.13335E+01 | -5.17836E+00 | -2.57573E+00 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|
| 1 | -4.8845E-01 | 1.8541E-01 | 2.9208E-01 | -5.8248E-01 | 3.7593E-01 | -8.409E-02 |
| 2 | 2.42572E+00 | 3.9755E-01 | 1.91557E+00 | -4.74575E+00 | 3.20931E+00 | -7.3215E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 1.37 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 1.7 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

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
