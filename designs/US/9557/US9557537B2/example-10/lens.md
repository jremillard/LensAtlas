# Wide-angle lens, 17 elements, 1 mm, f/2.4

- lens: US9557537B2/example-10
- source: US9557537B2
- example: Example 10, TABLE-US-00028 in text.md
- type: wide-angle lens
- elements: 17
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.4
- half_field_deg: 49.8
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Zoom lens for projection and
projection-type display apparatus". It has 17 elements and 2 aspheric surfaces. The focal length is
1 mm at f/2.4, with a half field of 49.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 49.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.2414 | 0.6118 | 1.491 / 57.58 | element 1, asphere |
| 2 | -36.664 | 0.5407 | air | asphere |
| 3 | 5.8111 | 0.2621 | 1.744 / 44.78 | element 2 |
| 4 | 2.6629 | 1.5984 | air |  |
| 5 | -10.3993 | 0.3497 | 1.7725 / 49.6 | element 3 |
| 6 | 4.2055 | 2.3433 | air |  |
| 7 | 12.395 | 0.2621 | 1.744 / 44.78 | element 4 |
| 8 | 4.8156 | 0.2489 | air |  |
| 9 | 5.0449 | 0.5643 | 1.51742 / 52.43 | element 5 |
| 10 | 31.9401 | 2.2188 | air |  |
| 11 | 23.0376 | 0.5991 | 1.7552 / 27.51 | element 6 |
| 12 | -10.8084 | 0.0262 | air |  |
| 13 | 8.4162 | 0.7582 | 1.51633 / 64.14 | element 7 |
| 14 | -9.7229 | 0.2444 | air |  |
| 15 | -7.8137 | 0.2184 | 1.618 / 63.33 | element 8 |
| 16 | 3.0445 | 0.9358 | 1.51633 / 64.14 | element 9 |
| 17 | -55.062 | 3.5208 | air |  |
| 18 | 7.7223 | 0.3496 | 1.80518 / 25.42 | element 10 |
| 19 | 3.9666 | 0.6165 | 1.51633 / 64.14 | element 11 |
| 20 | -6.3298 | 0.0622 | air |  |
| 21 | 3.7615 | 0.2184 | 1.51633 / 64.14 | element 12 |
| 22 | 11.3445 | 0.3547 | air |  |
| 23 | -4.0971 | 0.306 | 1.7725 / 49.6 | element 13 |
| 24 | 1.9902 | 0.0262 | air |  |
| 25 | 2.1758 | 0.5928 | 1.51633 / 64.14 | element 14 |
| 26 | 6.7273 | 0.013 | air |  |
| 27 | 2.5006 | 0.6554 | 1.48749 / 70.23 | element 15 |
| 28 | -3.0298 | 0.0262 | air |  |
| 29 | 4.468 | 0.2184 | 1.7859 / 44.2 | element 16 |
| 30 | 1.5567 | 0.0131 | air |  |
| 31 | 1.5995 | 0.6144 | 1.51633 / 64.14 | element 17 |
| 32 | -8.7398 | 3.731 | air |  |
| 33 | infinity | 0.2622 | 1.50847 / 61.19 |  |
| 34 | infinity | -0.006711 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.2 | 2.90389E-02 | 2.20476E-02 | -9.57729E-03 | 7.71011E-04 | 2.16446E-04 | -1.66417E-05 | -5.83316E-06 |
| 2 | -3.79783 | 3.38883E-02 | 1.16711E-02 | -2.71694E-03 | -6.89028E-04 | -2.73706E-04 | 9.24701E-05 | 2.49427E-05 |

| surface | A10 | A11 | A12 | A13 |
|---|---|---|---|---|
| 1 | 1.91692E-07 | 1.09708E-07 | 6.45575E-09 | -2.14238E-09 |
| 2 | 1.09299E-06 | -1.90353E-06 | -3.75364E-07 | 1.05684E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00028 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 3.905 | mm | 0.0156 | printed | TABLE-US-00028 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
