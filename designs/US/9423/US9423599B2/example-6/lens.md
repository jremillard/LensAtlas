# Zoom lens, 10 elements, 1 to 1.64 mm

- lens: US9423599B2/example-6
- source: US9423599B2
- example: Example 6, TABLE-US-00016 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 1 to 1.64
- f_number: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Projection zoom lens and projection type
display device". It has 10 elements and 2 aspheric surfaces. The focal length is 1 to 1.64 mm. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at a distance of 120.472 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: image heights up to 0.553.
- Image plane: the last thickness is the calculated paraxial image of the object.

| position | focal length | F-number | d4 | d6 | d8 | d20 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | not given | 1.411 | 1.054 | 0.083 | 1.49 | 0.000147 |
| 2 | 1.34 | 2.65 | 0.653 | 0.968 | 0.212 | 1.718 | 0.000738 |
| 3 | 1.64 | 2.81 | 0.307 | 0.753 | 0.35 | 1.86 | 0.000508 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.951 | 0.213 | 1.491 / 57.58 | element 1, asphere |
| 2 | -2.863 | 0.607 | air | asphere |
| 3 | -4.478 | 0.077 | 1.5163 / 64.14 | element 2 |
| 4 | 1.349 | d4 | air |  |
| 5 | 2.444 | 0.233 | 1.834 / 37.16 | element 3 |
| 6 | -103.668 | d6 | air |  |
| 7 | 1.232 | 0.233 | 1.6516 / 58.55 | element 4 |
| 8 | -13.925 | d8 | air |  |
| 9 | -4.259 | 0.047 | 1.5407 / 47.23 | element 5 |
| 10 | 0.841 | 0.042 | air |  |
| 11 | 1.56 | 0.137 | 1.7725 / 49.6 | element 6 |
| 12 | -4.448 | 0.025 | air |  |
| 13 | -1.75 | 0.047 | 1.7847 / 25.68 | element 7 |
| 14 | 1.555 | 0.053 | air |  |
| 15 | 1.32 | 0.361 | 1.4875 / 70.23 | element 8 |
| 16 | 2.713 | 0.117 | air |  |
| 17 | 221.972 | 0.114 | 1.7725 / 49.6 | element 9 |
| 18 | -1.973 | 0.009 | air |  |
| 19 | 4.724 | 0.125 | 1.713 / 53.87 | element 10 |
| 20 | -3.227 | d20 | air |  |
| 21 | infinity | 0.045 | 1.4875 / 70.23 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.88547 | 4.82221E-01 | 8.8772E-02 | -6.30184E-01 | 4.33252E-01 | -2.95186E-01 | 8.01222E-01 | -9.98347E-01 |
| 2 | 4.28004 | 4.71871E-01 | -1.32657E-02 | -1.86318E-01 | -4.54146E-01 | 1.24011E+00 | -1.14556E+00 | 8.54298E-01 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|
| 1 | 4.77611E-01 | -7.35872E-02 | 1.82774E-01 | -3.03054E-01 | 1.7686E-01 | -3.60216E-02 |
| 2 | -2.75941E+00 | 6.0507E+00 | -5.64921E+00 | 1.63871E+00 | 6.21237E-01 | -3.47704E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | TABLE-US-00016 or the text next to it |
| f_2 | focal length | position 2 | 1.34 | mm | 0.006 | printed | TABLE-US-00016 or the text next to it |
| f_3 | focal length | position 3 | 1.64 | mm | 0.00656 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Image height 0.553 mm at position 1: no field angle is given for it.
- Image height 0.553 mm at position 2: no field angle is given for it.
- Image height 0.553 mm at position 3: no field angle is given for it.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, conic
  constants, distance to the image, object distance.
- Field: the patent prints this height for every position.
- Aperture: the plots of the patent are labelled with these F-numbers.
