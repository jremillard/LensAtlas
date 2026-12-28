# Wide-angle lens, 18 elements, 9.6 mm, f/2.91

- lens: US7239456B2/example-5
- source: US7239456B2
- example: Example 5, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 18
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.6
- f_number: 2.91
- half_field_deg: 57.3
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Nikon Corporation from the patent "Super wide-angle lens system and
image-capturing device using the same". It has 18 elements and 3 aspheric surfaces. The focal length
is 9.6 mm at f/2.91, with a half field of 57.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 57.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.1249 | 3 | 1.834807 | element 1 |
| 2 | 36 | 10.0898 | air |  |
| 3 | 117.2702 | 5.6999 | 1.60342 | element 2 |
| 4 | -492.5233 | 0.2 | air |  |
| 5 | 63.621 | 2 | 1.834807 | element 3 |
| 6 | 23.9941 | 0.03 | 1.55389 | element 4 |
| 7 | 16.0045 | 3.1212 | air | asphere |
| 8 | 31.895 | 1.8 | 1.804 | element 5 |
| 9 | 15.0108 | 5.1519 | air |  |
| 10 | 26.1235 | 0.03 | 1.55389 | element 6, asphere |
| 11 | 27.7603 | 1.8 | 1.804 | element 7 |
| 12 | 21.3064 | 2.2465 | air |  |
| 13 | 93.4386 | 7.8645 | 1.834807 | element 8 |
| 14 | 15.0138 | 7.8966 | 1.581439 | element 9 |
| 15 | -22.8094 | 1 | air |  |
| 16 | -49.2357 | 5.2516 | 1.834807 | element 10 |
| 17 | 11.1925 | 3.6385 | 1.688931 | element 11 |
| 18 | -48.2372 | 2.5 | air |  |
| 19 | infinity | 2.5 | air | stop |
| 20 | -58.7292 | 7.2984 | 1.698947 | element 12 |
| 21 | -9.9231 | 1.2 | 1.834807 | element 13 |
| 22 | 64.6725 | 1 | air |  |
| 23 | 21.0819 | 4.6115 | 1.583126 | element 14, asphere |
| 24 | -18.9298 | 5.03444 | air |  |
| 25 | 252.2779 | 1.2 | 1.800999 | element 15 |
| 26 | 16.3556 | 7.3092 | 1.49782 | element 16 |
| 27 | -21.5606 | 0.7 | air |  |
| 28 | 214.8765 | 5.8458 | 1.49782 | element 17 |
| 29 | -16.2225 | 1.2 | 1.800999 | element 18 |
| 30 | -34.4814 | 39.49978 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|---|---|
| 7 | -0.4399 | -2.1219E-04 | -6.2117E-05 | -7.7649E-07 | 2.6144E-07 | -1.0854E-09 | 2.5097E-12 | -4.3508E-16 |
| 10 | -98 | 1.5638E-03 | -2.2761E-05 | -6.9812E-06 | 1.3536E-07 | 1.6737E-09 | 8.383E-12 | -3.0489E-14 |
| 23 | -1.1486 | -8.5063E-05 | -1.4591E-05 | -5.2319E-07 | -8.0478E-08 | 1.6567E-09 | -1.5604E-11 | 6.4136E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.6 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
