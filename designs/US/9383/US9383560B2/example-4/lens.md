# Camera lens, 16 elements, 1 mm, f/1.6

- lens: US9383560B2/example-4
- source: US9383560B2
- example: Example 4, TABLE-US-00010 in text.md
- type: camera lens
- elements: 16
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.6
- half_field_deg: 35.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Zoom lens for projection and projection-type
display apparatus". It has 16 elements and 2 aspheric surfaces. The focal length is 1 mm at f/1.6,
with a half field of 35.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given. Use surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.3287 | 0.2492 | 1.491 / 57.58 | element 1, asphere |
| 2 | 8.1491 | 0.2339 | air | asphere |
| 3 | 2.9592 | 0.1402 | 1.497 / 81.54 | element 2 |
| 4 | 1.7309 | 0.8297 | air |  |
| 5 | infinity | 0.1298 | 1.58913 / 61.14 | element 3 |
| 6 | 8.8492 | 0.3419 | air |  |
| 7 | -4.5678 | 0.1194 | 1.69895 / 30.13 | element 4 |
| 8 | 3.9386 | 2.3404 | air |  |
| 9 | -84.6941 | 0.3466 | 1.7859 / 44.2 | element 5 |
| 10 | -5.2072 | 0.0748 | air |  |
| 11 | 5.2341 | 0.309 | 1.804 / 46.57 | element 6 |
| 12 | 32.302 | 0.6086 | air |  |
| 13 | 3.8444 | 0.4456 | 1.7725 / 49.6 | element 7 |
| 14 | -7.5476 | 0.1043 | 1.56384 / 60.67 | element 8 |
| 15 | 7.5109 | 0.6779 | air |  |
| 16 | -11.0474 | 0.0957 | 1.713 / 53.87 | element 9 |
| 17 | 4.0961 | 1.4996 | air |  |
| 18 | 4.39 | 0.0609 | 1.80518 / 25.42 | element 10 |
| 19 | 2.4063 | 0.0792 | air |  |
| 20 | 5.8584 | 0.2076 | 1.7859 / 44.2 | element 11 |
| 21 | -3.6972 | 0.0972 | air |  |
| 22 | -1.7814 | 0.0919 | 1.7552 / 27.51 | element 12 |
| 23 | 2.387 | 0.3433 | 1.618 / 63.33 | element 13 |
| 24 | -2.6657 | 0.4089 | air |  |
| 25 | 7.5621 | 0.3028 | 1.497 / 81.54 | element 14 |
| 26 | -4.3593 | 0.0155 | air |  |
| 27 | 20.944 | 0.1736 | 1.80518 / 25.42 | element 15 |
| 28 | -18.6908 | 0.0662 | air |  |
| 29 | 7.4413 | 0.3118 | 1.713 / 53.87 | element 16 |
| 30 | -4.8936 | 0.8487 | air |  |
| 31 | infinity | 1.5057 | 1.51633 / 64.14 |  |
| 32 | infinity | 0.000053 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 1 | 72.8661 | 1.30502E-02 | -1.89938E-03 | -3.2127E-04 | -4.1466E-04 | 4.07749E-05 | -4.12321E-06 | 1.09323E-06 |
| 2 | -1.334758 | 3.45078E-03 | 2.99205E-04 | -4.42507E-04 | -5.67211E-04 | -3.15817E-04 | 1.58873E-04 | -3.5091E-06 |

| surface | A11 | A12 | A13 | A14 | A15 |
|---|---|---|---|---|---|
| 1 | -2.8668E-06 | 1.32671E-06 | -6.03375E-08 | -1.04471E-07 | -1.26103E-08 |
| 2 | -2.76271E-06 | 4.94952E-07 | -1.65721E-07 | 1.78761E-07 | -7.82885E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00010 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.842 | mm | 0.00737 | printed | TABLE-US-00010 or the text next to it |
| ih | image height of the chief ray, magnitude | 35.3 deg | 0.7009 | mm | 0.014 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, conic constants.
- **Doubtful value** `ih` (no ray gets through): no ray gets through at this field.
