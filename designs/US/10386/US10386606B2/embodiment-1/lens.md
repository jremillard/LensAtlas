# Zoom lens, 17 elements, 24.7 to 67.8 mm, f/2.88

- lens: US10386606B2/embodiment-1
- source: US10386606B2
- example: Numerical Embodiment 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.7 to 67.8
- f_number: 2.88
- half_field_deg: 43.09 to 17.44
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Electronics Co., Ltd. from the patent "Zoom lens and imaging device". It has
17 elements and 8 aspheric surfaces. The focal length is 24.7 to 67.8 mm at f/2.88, with a half
field of 43.09 to 17.44 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 14 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d13 | d19 | d23 | d32 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 24.7 | 2.88 | 43.09 | 0.836 | 13.272 | 13.558 | 2.547 | 5.968 | 11.102 |
| 2 | 32 | 2.88 | 35.16 | 1.402 | 12.789 | 7.916 | 3.241 | 4.456 | 18.045 |
| 3 | 67.8 | 2.88 | 17.44 | 30.643 | 8.73 | 1.4 | 2.53 | 2.109 | 31.678 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 369.951 | 2.1 | 1.84667 / 23.79 | element 1 |
| 2 | 102.245 | 5.95 | 1.755 / 52.33 | element 2 |
| 3 | 1322.049 | 0.15 | air |  |
| 4 | 65.282 | 5.64 | 1.7725 / 49.61 | element 3 |
| 5 | 171.485 | d5 | air |  |
| 6 | 150.264 | 1.68 | 1.883 / 40.81 | element 4 |
| 7 | 20.208 | 10.06 | air |  |
| 8 | -70.89 | 1.5 | 1.7396 / 49.1 | element 5, asphere |
| 9 | 70.74 | 0.15 | air | asphere |
| 10 | 49.298 | 5.56 | 1.84667 / 23.79 | element 6 |
| 11 | -75.71 | d11 | air |  |
| 12 | -28.013 | 0.9 | 1.618 / 63.39 | element 7 |
| 13 | -109.598 | d13 | air |  |
| 14 | infinity | 1.7 | air | stop |
| 15 | 30.688 | 9.42 | 1.5893 / 60.6 | element 8, asphere |
| 16 | -38.375 | 0.15 | air | asphere |
| 17 | 53.156 | 6.62 | 1.497 / 81.61 | element 9 |
| 18 | -38.007 | 1.25 | 1.80518 / 25.46 | element 10 |
| 19 | -1188.191 | d19 | air |  |
| 20 | -116.333 | 1.3 | 1.69012 / 52.9 | element 11, asphere |
| 21 | 27.142 | 1.78 | air | asphere |
| 22 | 38.815 | 2.4 | 1.76182 / 26.61 | element 12 |
| 23 | 84.387 | d23 | air |  |
| 24 | 26.983 | 8.51 | 1.497 / 81.61 | element 13 |
| 25 | -51.771 | 0.15 | air |  |
| 26 | 35.045 | 9.82 | 1.497 / 81.61 | element 14 |
| 27 | -23.971 | 1.3 | 1.8045 / 39.64 | element 15 |
| 28 | 77.308 | 8.02 | air |  |
| 29 | -16.876 | 1.77 | 1.8047 / 40.9 | element 16, asphere |
| 30 | -36.696 | 0.15 | air | asphere |
| 31 | 200 | 3.29 | 1.92287 / 20.88 | element 17 |
| 32 | -101.48 | d32 | air |  |
| 33 | infinity | 3 | 1.5168 / 64.2 |  |
| 34 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | 3.00297E-06 | -1.2461E-08 | 1.13175E-11 | -2.13491E-14 |
| 9 | 0 | -2.14775E-06 | -1.4037E-08 | -8.3352E-13 | -5.05437E-15 |
| 15 | 0 | -9.1774E-06 | -1.2201E-09 | -6.19858E-13 | -2.67254E-14 |
| 16 | 0 | 6.13088E-06 | -1.1896E-08 | 3.32451E-11 | -5.26947E-14 |
| 20 | 0 | -4.03409E-06 | 5.7264E-09 | 3.38692E-11 | -6.65735E-14 |
| 21 | 0 | -1.39239E-05 | 1.8341E-08 | -3.63238E-11 | 3.38946E-14 |
| 29 | 0 | 5.35184E-06 | 1.3389E-07 | -3.8791E-10 | 2.46755E-12 |
| 30 | 0 | 1.76585E-05 | 7.11614E-08 | -1.55511E-10 | 2.18323E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.7 | mm | 0.0988 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.09 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 32 | mm | 0.128 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 35.16 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 67.8 | mm | 0.271 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 17.44 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: surface 21, A8. The table gives 3.63238E-11, and this file uses -3.63238E-11
  (another sign). Of all changes of one number it makes the picture sharpest: the blur on the axis
  is about 36 times smaller, and over the field about 3 times.
- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- The focus on the axis is not sharp at position 3 with the printed numbers and F-number. It gets
  sharp with A8 of surface 21 with the opposite sign, so that term may be misprinted. The table has
  it as printed.
