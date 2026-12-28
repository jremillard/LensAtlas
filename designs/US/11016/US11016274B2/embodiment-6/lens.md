# Wide-angle lens, 13 elements, 17.83 mm, f/1.7

- lens: US11016274B2/embodiment-6
- source: US11016274B2
- example: Numerical Embodiment 6, TABLE-US-00006 in text.md
- type: wide-angle lens
- elements: 13
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 17.83
- f_number: 1.7
- half_field_deg: 50.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Fixed focal length lens and image
pickup apparatus". It has 13 elements and 5 aspheric surfaces. The focal length is 17.83 mm at
f/1.7, with a half field of 50.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1136.931 | 2.32 | 1.58313 / 59.4 | element 1, asphere |
| 2 | 22.749 | 15.34 | air | asphere |
| 3 | 74.032 | 1.88 | 1.9027 / 31 | element 2 |
| 4 | 32.21 | 9.39 | air | asphere |
| 5 | -41.165 | 1.55 | 1.497 / 81.5 | element 3 |
| 6 | 91.886 | 5.92 | 1.90043 / 37.4 | element 4 |
| 7 | -90.508 | 0.5 | air |  |
| 8 | 63.384 | 5.75 | 1.9027 / 31 | element 5, asphere |
| 9 | -128.499 | 2.52 | air |  |
| 10 | 125.91 | 4.66 | 1.816 / 46.6 | element 6 |
| 11 | -46.62 | 1.5 | 1.51742 / 52.4 | element 7 |
| 12 | 19.625 | 4.84 | air |  |
| 13 | -76.613 | 1.68 | 1.56732 / 42.8 | element 8 |
| 14 | 76.613 | 0.2 | air |  |
| 15 | 23.374 | 7.18 | 1.497 / 81.5 | element 9 |
| 16 | -72.695 | 1.24 | air |  |
| 17 | infinity | 2 | air | stop |
| 18 | -94.929 | 7.57 | 1.497 / 81.5 | element 10 |
| 19 | -15.574 | 1.28 | 1.8919 / 37.1 | element 11 |
| 20 | -150.999 | 0.19 | air |  |
| 21 | 45.933 | 9.38 | 1.497 / 81.5 | element 12 |
| 22 | -24.756 | 0.2 | air |  |
| 23 | 4276.573 | 5.58 | 1.51633 / 64.1 | element 13, asphere |
| 24 | -41.214 | 41.36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 7.10659E-04 | -1.43631E-05 | -6.59966E-07 | 2.8368E-09 | 4.40268E-09 | -2.55113E-10 | 6.34594E-12 |
| 2 | 0 | 9.30501E-04 | -8.46935E-05 | 1.12556E-05 | -1.35642E-06 | 9.15283E-08 | -2.45578E-09 | -7.26938E-11 |
| 4 | -0.89398 | 0 | 2.09271E-05 | 0 | 7.65116E-08 | 0 | -3.83676E-10 | 0 |
| 8 | -4.19503 | 1.01824E-04 | -4.17127E-05 | 1.18492E-05 | -1.64828E-06 | 7.56276E-08 | 1.05162E-08 | -1.73354E-09 |
| 23 | -218049000 | 0 | -1.93727E-05 | 0 | 6.69563E-09 | 0 | -7.31034E-10 | 0 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 1 | -8.65537E-14 | 1.33335E-15 | -3.98936E-17 | 1.27279E-20 | 1.00617E-19 | -4.24417E-21 | 5.53976E-23 |
| 2 | 3.31914E-12 | 3.81277E-13 | -3.05445E-14 | 9.69473E-16 | -3.60729E-17 | 1.50361E-18 | -2.4881E-20 |
| 4 | 3.40334E-12 | 0 | -6.854E-15 | 0 | 0 | 0 | 0 |
| 8 | 6.88682E-11 | 5.95968E-12 | -1.00599E-12 | 7.45637E-14 | -3.53901E-15 | 1.02461E-16 | -1.34229E-18 |
| 23 | 1.01393E-11 | 0 | -8.18714E-14 | 0 | 3.32855E-16 | 0 | -5.39375E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.83 | mm | 0.0713 | printed | TABLE-US-00006 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 41.36 | mm | 0.165 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 50.5 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
