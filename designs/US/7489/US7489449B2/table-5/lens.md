# Zoom lens, 11 elements, 16.75 to 26.72 mm, f/2.2 to 2.82

- lens: US7489449B2/table-5
- source: US7489449B2
- example: Table 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.75 to 26.72
- f_number: 2.2 to 2.82
- half_field_deg: 33.6 to 22.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujinon Corporation from the patent "Zoom lens for projection and projection display
device". It has 11 elements and 2 aspheric surfaces. The focal length is 16.75 to 26.72 mm at f/2.2
to 2.82, with a half field of 33.6 to 22.4 degrees. The table gives 3 positions.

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
| 1 | 16.75 | 2.2 | 33.6 | 20.4 | 22.19 | 1.1 | 33.5 | 0.517416 |
| 2 | 21.16 | 2.49 | 27.6 | 9.91 | 23.04 | 1.82 | 39.3 | 0.422819 |
| 3 | 26.72 | 2.82 | 22.4 | 2.01 | 22.57 | 2.93 | 45.91 | 0.26722 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.242 | 5.6 | 1.5168 / 64.2 | element 1 |
| 2 | 261.274 | 0.5 | air |  |
| 3 | 37.478 | 1.61 | 1.755 / 52.3 | element 2 |
| 4 | 20.346 | 5.25 | air |  |
| 5 | 83.631 | 1.4 | 1.834 / 37.2 | element 3 |
| 6 | 23.466 | 3.89 | air |  |
| 7 | 217.203 | 3.74 | 1.84666 / 23.8 | element 4 |
| 8 | -53.12 | 0.22 | air |  |
| 9 | -52.76 | 1.3 | 1.6779 / 55.3 | element 5 |
| 10 | 43.29 | d10 | air |  |
| 11 | 44.643 | 3.92 | 1.54814 / 45.8 | element 6 |
| 12 | -117.149 | d12 | air |  |
| 13 | 24.256 | 4.16 | 1.72 / 46 | element 7 |
| 14 | -56.377 | d14 | air |  |
| 15 | 433.084 | 1.5 | 1.68893 / 31.1 | element 8, asphere |
| 16 | 18.185 | 3.04 | air | asphere |
| 17 | -23.848 | 1.2 | 1.80518 / 25.4 | element 9 |
| 18 | 204.612 | 0.15 | air |  |
| 19 | 376.565 | 3.21 | 1.58313 / 59.4 | element 10 |
| 20 | -29.925 | 0.53 | air |  |
| 21 | 244.913 | 4.98 | 1.6393 / 44.9 | element 11 |
| 22 | -20.232 | d22 | air |  |
| 23 | infinity | 3 | 1.48749 / 70.2 |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 15 | -1 | -1.2230718E-04 | -4.2430283E-05 | -3.4092379E-06 | -8.6972222E-08 | 7.1484629E-09 | 1.1757361E-09 | 1.1978347E-10 |
| 16 | -1 | -8.9500376E-05 | 6.7172376E-06 | -2.5483986E-06 | 8.7431785E-09 | 1.1929007E-08 | 9.5934489E-10 | -1.896446E-11 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 15 | 1.0324842E-11 | 5.597268E-13 | -3.3085418E-14 | -1.0588648E-14 | -3.6622081E-16 | -1.2626284E-15 | 4.4199041E-17 |
| 16 | -1.4717821E-11 | -2.0964357E-12 | -9.0025225E-14 | 3.7881613E-14 | 1.169165E-14 | -1.8769971E-15 | 7.2676141E-17 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 15 | 8.6690083E-18 | 2.0826063E-21 | 2.4986267E-37 | 3.9921875E-38 |
| 16 | -1.1646457E-18 | -8.7157272E-33 | -7.3608398E-38 | -1.0839844E-38 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.75 | mm | 0.067 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 21.16 | mm | 0.0846 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 26.72 | mm | 0.107 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
