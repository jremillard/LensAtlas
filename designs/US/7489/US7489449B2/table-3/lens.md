# Zoom lens, 11 elements, 16.75 to 26.72 mm, f/2.2 to 2.85

- lens: US7489449B2/table-3
- source: US7489449B2
- example: Table 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.75 to 26.72
- f_number: 2.2 to 2.85
- half_field_deg: 33.5 to 22.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujinon Corporation from the patent "Zoom lens for projection and projection display
device". It has 11 elements and 2 aspheric surfaces. The focal length is 16.75 to 26.72 mm at f/2.2
to 2.85, with a half field of 33.5 to 22.4 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d10 | d12 | d14 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 16.75 | 2.2 | 33.5 | 21.14 | 20.53 | 1.03 | 33.5 | 0.53043 |
| 2 | 21.17 | 2.5 | 27.6 | 10.85 | 21.57 | 2.08 | 38.86 | 0.432328 |
| 3 | 26.72 | 2.85 | 22.4 | 3.49 | 20.31 | 3.62 | 44.8 | 0.290202 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.736 | 6.03 | 1.5168 / 64.2 | element 1 |
| 2 | 295.794 | 0.5 | air |  |
| 3 | 36.714 | 1.61 | 1.7725 / 49.6 | element 2 |
| 4 | 20.487 | 5.48 | air |  |
| 5 | 96.694 | 1.4 | 1.834 / 37.2 | element 3 |
| 6 | 23.019 | 4.28 | air |  |
| 7 | 685.397 | 3.68 | 1.84666 / 23.8 | element 4 |
| 8 | -47.457 | 0.2 | air |  |
| 9 | -43.752 | 1.3 | 1.56384 / 60.7 | element 5 |
| 10 | 41.087 | d10 | air |  |
| 11 | 43.375 | 3.69 | 1.60342 / 38 | element 6 |
| 12 | -196.323 | d12 | air |  |
| 13 | 22.937 | 4.25 | 1.61272 / 58.7 | element 7 |
| 14 | -61.417 | d14 | air |  |
| 15 | 74.827 | 1.5 | 1.68893 / 31.1 | element 8, asphere |
| 16 | 18.18 | 3.09 | air | asphere |
| 17 | -21.254 | 1.2 | 1.80518 / 25.4 | element 9 |
| 18 | 100.782 | 0.15 | air |  |
| 19 | 170.615 | 3.49 | 1.58913 / 61.2 | element 10 |
| 20 | -25.579 | 0.2 | air |  |
| 21 | 112.014 | 5.06 | 1.62004 / 36.3 | element 11 |
| 22 | -21.468 | d22 | air |  |
| 23 | infinity | 3 | 1.48749 / 70.2 |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 15 | -1 | -7.9591626E-05 | -3.951549E-05 | -3.4244703E-06 | -9.4250262E-08 | 6.1440593E-09 | 1.0645256E-09 | 1.1050783E-10 |
| 16 | -1 | -3.9701683E-05 | 8.4130783E-07 | -2.6608757E-06 | 2.1560723E-08 | 1.3872093E-08 | 1.0766851E-09 | -2.5105616E-11 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 15 | 9.7472559E-12 | 5.0631064E-13 | -5.4447386E-14 | -2.0833345E-14 | -3.3494952E-15 | -2.3822591E-16 | -2.8085182E-17 |
| 16 | -1.7479264E-11 | -2.5756205E-12 | -1.7364162E-13 | 1.4328772E-14 | 6.500551E-15 | 7.8565064E-16 | -1.1350333E-16 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 15 | 1.0107697E-17 | 2.0826063E-21 | 2.4986267E-37 | 3.9921875E-38 |
| 16 | -1.1529447E-18 | -8.7157272E-33 | -7.3608398E-38 | -1.0839844E-38 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.75 | mm | 0.067 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 21.17 | mm | 0.0847 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 26.72 | mm | 0.107 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
