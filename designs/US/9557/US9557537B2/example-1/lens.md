# Wide-angle lens, 17 elements, 1 mm, f/2.4

- lens: US9557537B2/example-1
- source: US9557537B2
- example: Example 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 17
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.4
- half_field_deg: 48
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Zoom lens for projection and
projection-type display apparatus". It has 17 elements and 2 aspheric surfaces. The focal length is
1 mm at f/2.4, with a half field of 48 degrees.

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
- Half field: 48.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.2339 | 0.6111 | 1.491 / 57.58 | element 1, asphere |
| 2 | -36.62 | 0.2121 | air | asphere |
| 3 | 6.463 | 0.2618 | 1.713 / 53.87 | element 2 |
| 4 | 2.1936 | 1.9428 | air |  |
| 5 | -4.5949 | 0.3492 | 1.7725 / 49.6 | element 3 |
| 6 | -82.0382 | 2.1973 | air |  |
| 7 | 22.6692 | 0.3491 | 1.801 / 34.97 | element 4 |
| 8 | 6.7254 | 0.662 | air |  |
| 9 | 189.8556 | 0.5931 | 1.51633 / 64.14 | element 5 |
| 10 | -7.3481 | 1.833 | air |  |
| 11 | 25.0172 | 0.6111 | 1.71736 / 29.52 | element 6 |
| 12 | -17.4883 | 0.1587 | air |  |
| 13 | 7.947 | 0.5454 | 1.51742 / 52.43 | element 7 |
| 14 | -45.2934 | 0.3153 | air |  |
| 15 | -18.3154 | 0.2182 | 1.618 / 63.33 | element 8 |
| 16 | 3.5197 | 0.4066 | air |  |
| 17 | 3.8078 | 0.8087 | 1.51742 / 52.43 | element 9 |
| 18 | -11.5501 | 3.9209 | air |  |
| 19 | 25.6792 | 0.2182 | 1.801 / 34.97 | element 10 |
| 20 | 4.4693 | 0.4889 | 1.48749 / 70.23 | element 11 |
| 21 | -4.9179 | 0.0711 | air |  |
| 22 | 12.236 | 0.2209 | 1.51633 / 64.14 | element 12 |
| 23 | -5.7097 | 0.235 | air |  |
| 24 | -3.0566 | 0.5477 | 1.7725 / 49.6 | element 13 |
| 25 | 2.1103 | 0.0261 | air |  |
| 26 | 2.2745 | 0.4421 | 1.48749 / 70.23 | element 14 |
| 27 | -10.5175 | 0.0261 | air |  |
| 28 | 2.368 | 0.6755 | 1.51633 / 64.14 | element 15 |
| 29 | -3.6725 | 0.0261 | air |  |
| 30 | 14.5344 | 0.2181 | 1.804 / 46.57 | element 16 |
| 31 | 1.6427 | 0.0261 | air |  |
| 32 | 1.7388 | 0.4307 | 1.58913 / 61.14 | element 17 |
| 33 | -8.7293 | 3.8807 | air |  |
| 34 | infinity | 0.2619 | 1.50847 / 61.19 |  |
| 35 | infinity | -0.008263 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.2 | 2.35617E-02 | 2.62012E-02 | -9.44838E-03 | 6.15118E-04 | 2.21754E-04 | -1.35923E-05 | -4.90001E-06 |
| 2 | -3.79783 | 2.79988E-02 | 1.33531E-02 | -1.82872E-03 | -8.20912E-04 | -1.14104E-04 | 1.08794E-05 | 9.48372E-06 |

| surface | A10 | A11 | A12 |
|---|---|---|---|
| 1 | -3.56069E-08 | 5.47945E-08 | 3.60075E-09 |
| 2 | 1.43417E-06 | 2.43244E-07 | -1.5169E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 4.054 | mm | 0.0162 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
