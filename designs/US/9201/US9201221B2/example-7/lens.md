# Camera lens, 20 elements, 4.85 mm, f/1.9

- lens: US9201221B2/example-7
- source: US9201221B2
- example: Example 7, TABLE-US-00013 in text.md
- type: camera lens
- elements: 20
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.85
- f_number: 1.9
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Wide-angle projection lens and projection
display device using the same". It has 20 elements and 6 aspheric surfaces. The focal length is 4.85
mm at f/1.9.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100.563 | 3.3 | 1.5168 / 64.2 | element 1 |
| 2 | 94.596 | 15 | air |  |
| 3 | -41.693 | 7.5 | 1.491 / 57.6 | element 2, asphere |
| 4 | -71.146 | 3.47 | air | asphere |
| 5 | 73.181 | 7 | 1.491 / 57.6 | element 3, asphere |
| 6 | 35.851 | 11.39 | air |  |
| 7 | 54.41 | 3.95 | 1.6968 / 55.5 | element 4, asphere |
| 8 | 37.876 | 4.55 | air |  |
| 9 | 42.518 | 3.1 | 1.618 / 63.3 | element 5 |
| 10 | 31.752 | 10.8 | air |  |
| 11 | 83.651 | 2.2 | 1.755 / 52.3 | element 6 |
| 12 | 19.94 | 21.61 | air |  |
| 13 | -53.837 | 2 | 1.84666 / 23.8 | element 7 |
| 14 | 31.098 | 10.9 | 1.65412 / 39.7 | element 8 |
| 15 | -45.002 | 0.82 | air |  |
| 16 | -244.639 | 2.68 | 1.7725 / 49.6 | element 9 |
| 17 | 19.162 | 9.16 | 1.72047 / 34.7 | element 10 |
| 18 | 445.461 | 21.64 | air |  |
| 19 | 31.372 | 4.94 | 1.80518 / 25.4 | element 11 |
| 20 | -40.452 | 0.78 | air |  |
| 21 | -33.605 | 5.76 | 1.83481 / 42.7 | element 12 |
| 22 | 14.878 | 8.21 | 1.6398 / 34.5 | element 13 |
| 23 | 840.103 | 0.2 | air |  |
| 24 | 42.184 | 4.86 | 1.497 / 81.5 | element 14 |
| 25 | -37.57 | 0.21 | air |  |
| 26 | -91.057 | 2.82 | 1.51007 / 56.2 | element 15, asphere |
| 27 | -39.747 | 0.3 | air | asphere |
| 28 | 1079.85 | 1.25 | 1.83481 / 42.7 | element 16 |
| 29 | 27.97 | 8.96 | 1.497 / 81.5 | element 17 |
| 30 | -17.799 | 0.25 | air |  |
| 31 | -17.323 | 1.3 | 1.7847 / 26.3 | element 18 |
| 32 | 34.898 | 8.84 | 1.497 / 81.5 | element 19 |
| 33 | -23.423 | 0.2 | air |  |
| 34 | 47.278 | 8.78 | 1.497 / 81.5 | element 20 |
| 35 | -42.419 | 9.1 | air |  |
| 36 | infinity | 25 | 1.5168 / 64.2 |  |
| 37 | infinity | 0.01 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 1.14615E-04 | 1.42164E-05 | -3.78187E-07 | 7.93264E-10 | 3.80144E-11 | 3.03945E-13 | 1.50892E-14 |
| 4 | 0 | 3.89528E-06 | 1.44254E-06 | -5.59105E-08 | -6.6199E-12 | 1.28145E-11 | -1.64594E-14 | -1.77938E-15 |
| 5 | 0 | 2.31257E-05 | -3.67774E-07 | -5.62087E-08 | 8.43466E-11 | 2.49355E-11 | -2.60388E-13 | -9.35956E-16 |
| 7 | 0 | 1.24412E-04 | 1.76125E-05 | -5.56155E-07 | 1.93164E-09 | 1.77319E-10 | -2.27424E-12 | -2.41112E-14 |
| 26 | 0 | 0 | -2.59351E-05 | 4.75776E-06 | -1.42727E-07 | -4.41533E-08 | 7.80095E-09 | -6.03164E-10 |
| 27 | 0 | 0 | -1.53198E-05 | 6.5767E-06 | -6.85448E-07 | 1.21106E-08 | 5.8653E-09 | -6.91668E-10 |

| surface | A10 | A11 | A12 | A13 |
|---|---|---|---|---|
| 3 | -3.48552E-16 | -1.37753E-17 | 3.39433E-19 | 0 |
| 4 | 1.7153E-17 | 0 | 0 | 0 |
| 5 | 8.21559E-18 | -1.06587E-19 | 1.32097E-21 | 0 |
| 7 | 4.96752E-16 | 3.74253E-18 | -1.15547E-19 | 6.13134E-22 |
| 26 | 2.00483E-11 | 0 | 0 | 0 |
| 27 | 2.48171E-11 | 9.16431E-21 | 1.29237E-21 | -1.90794E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.85 | mm | 0.0194 | printed | TABLE-US-00013 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 25.57 | mm | 0.102 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
