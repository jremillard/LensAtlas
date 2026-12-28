# Telephoto lens, 15 elements, 242.517 mm, f/4.12

- lens: US10739556B2/example-6
- source: US10739556B2
- example: Example 6, TABLE-US-00011 in text.md
- type: telephoto lens
- elements: 15
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 242.517
- f_number: 4.12
- half_field_deg: 6.7
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 15 elements and 2 aspheric surfaces. The focal length is 242.517 mm at f/4.12, with a half field
of 6.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 438.58008 | 4.342 | 1.48749 / 70.24 | element 1 |
| 2 | -438.58008 | 0.25 | air |  |
| 3 | 107.32089 | 8.322 | 1.497 / 81.54 | element 2 |
| 4 | -279.53618 | 1.95 | 1.6516 / 58.62 | element 3 |
| 5 | 275.04981 | 5.997 | air |  |
| 6 | 50.56998 | 2.204 | 1.51742 / 52.43 | element 4 |
| 7 | 35.05153 | 10.112 | 1.497 / 81.54 | element 5 |
| 8 | 90.51726 | 8.827 | air |  |
| 9 | 58.28612 | 4.202 | 1.90366 / 31.31 | element 6 |
| 10 | 118.42 | 2.97 | 1.8061 / 40.93 | element 7 |
| 11 | 35.26634 | 14.99 | air |  |
| 12 | 42.39364 | 2.31 | 1.56732 / 42.82 | element 8 |
| 13 | 29.63183 | 7.04 | 1.43875 / 94.66 | element 9 |
| 14 | 429.4761 | 8.568 | air |  |
| 15 | infinity | 4.335 | air | stop |
| 16 | 357.12638 | 1.025 | 1.76521 / 32.85 | element 10, asphere |
| 17 | 55.83052 | 3.031 | air | asphere |
| 18 | -70.85488 | 2.878 | 1.70945 / 56.03 | element 11 |
| 19 | 104.88455 | 7.611 | air |  |
| 20 | 139.85427 | 2.666 | 1.95034 / 27.48 | element 12 |
| 21 | 75.47311 | 7.642 | 1.70975 / 29.51 | element 13 |
| 22 | -116.78453 | 21.988 | air |  |
| 23 | 109.49943 | 5.704 | 1.57996 / 40.35 | element 14 |
| 24 | -82.49903 | 11.53 | air |  |
| 25 | -65.44503 | 2.406 | 2.00001 / 27.82 | element 15 |
| 26 | -129.77188 | 68.816 | air |  |
| 27 | infinity | 3.2 | 1.5168 / 64.2 |  |
| 28 | infinity | 0.023 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 16 | 3.2641687 | -2.4157292E-07 | -1.8845838E-07 | 1.9756598E-09 | 6.4542287E-11 | 4.0955448E-14 | -8.1675328E-14 | -7.4024136E-15 |
| 17 | -0.01461694 | -3.4281116E-07 | -8.5297902E-07 | -1.0996087E-08 | -1.2575554E-13 | 4.6204547E-12 | -5.7013968E-14 | -2.6331635E-14 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 16 | -9.1764222E-16 | -1.1834289E-16 | -9.905716E-18 | -1.1112985E-18 | -1.1228893E-20 | 1.4664311E-21 | 3.4413852E-23 |
| 17 | -2.8473312E-15 | -1.8498833E-16 | -1.045024E-17 | -2.4798929E-18 | -4.3326607E-20 | -5.1172447E-21 | 3.4049552E-22 |

| surface | A17 |
|---|---|
| 16 | -5.2515832E-24 |
| 17 | 2.3364426E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 242.517 | mm | 0.97 | printed | TABLE-US-00011 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 70.949 | mm | 0.284 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
