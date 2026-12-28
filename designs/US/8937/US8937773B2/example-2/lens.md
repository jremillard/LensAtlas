# Wide-angle lens, 12 elements, 1 mm, f/2.42

- lens: US8937773B2/example-2
- source: US8937773B2
- example: Example 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 12
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.42
- half_field_deg: 61.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Fujifilm Corporation from the patent "Projection lens and projection display
apparatus". It has 12 elements and 4 aspheric surfaces. The focal length is 1 mm at f/2.42, with a
half field of 61.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 21.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 61.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1325.9571 | 0.6214 | 1.491 / 57.58 | element 1, asphere |
| 2 | 7.4311 | 3.7842 | air | asphere |
| 3 | 13.4516 | 0.407 | 1.72342 / 37.95 | element 2 |
| 4 | 4.0142 | 1.3346 | air |  |
| 5 | 6.5423 | 0.2796 | 1.744 / 44.78 | element 3 |
| 6 | 2.8754 | 1.6544 | air |  |
| 7 | -10.6098 | 0.2734 | 1.62041 / 60.29 | element 4 |
| 8 | 5.1241 | 2.3038 | air |  |
| 9 | 9.9221 | 2.3286 | 1.8061 / 33.27 | element 5 |
| 10 | -9.9221 | 1.4399 | air |  |
| 11 | 3.3276 | 1.2366 | 1.56732 / 42.82 | element 6 |
| 12 | -5.3306 | 0.1864 | 1.7725 / 49.6 | element 7 |
| 13 | 1.8166 | 0.0079 | air |  |
| 14 | 1.8351 | 1.1542 | 1.60342 / 38.03 | element 8 |
| 15 | -4.9676 | 0.0079 | air |  |
| 16 | -4.7133 | 0.3107 | 1.90366 / 31.32 | element 9 |
| 17 | 6.1924 | 0.0699 | air |  |
| 18 | 2.7242 | 0.814 | 1.58313 / 59.46 | element 10, asphere |
| 19 | -3.5859 | 0.0761 | air | asphere |
| 20 | -35.1036 | 0.9321 | 1.80518 / 25.42 | element 11 |
| 21 | 2.3999 | 0.0062 | air | stop |
| 22 | 2.4748 | 0.9212 | 1.48749 / 70.23 | element 12 |
| 23 | -2.4748 | 3.573 | air |  |
| 24 | infinity | 0.1631 | 1.51633 / 64.14 |  |
| 25 | infinity | 0.1087 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -11.000009 | 1.9328352E-03 | 2.03019E-03 | -3.01836E-04 | 2.2640893E-06 | 3.2064571E-06 | -2.4694374E-07 | 4.1703046E-09 |
| 2 | -6.2638545 | 4.1344581E-03 | 3.3603791E-04 | 6.0967174E-04 | -7.9063426E-05 | -1.1250802E-05 | 7.3021737E-07 | 1.9855221E-07 |
| 18 | 0 | 0 | -4.8648545E-03 | 0 | 9.209199E-04 | 0 | 1.1771058E-03 | 0 |
| 19 | 0 | 0 | 1.7823156E-02 | 0 | 1.5482808E-03 | 0 | -1.1633665E-03 | 0 |

| surface | A10 | A11 | A12 |
|---|---|---|---|
| 1 | -2.2412966E-09 | 5.2560606E-10 | -2.882201E-11 |
| 2 | -1.8166215E-08 | 0 | 0 |
| 18 | 1.5556732E-03 | 0 | 0 |
| 19 | 3.2876421E-03 | 8.9661546E-10 | -5.9177528E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 3.783 | mm | 0.0151 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 61.5 deg | 1.8795 | mm | 0.0376 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height, stop.
- No stop is marked in the patent. Surface 21 is used because the printed reduction-side pupil
  distance (-5.106) puts the stop just (0.13 mm) in front of it; with the stop on surface 1 no
  off-axis rays pass. The image height is half the printed image circle diameter.
- **Doubtful value** `ih` (no ray gets through): the printed image height is 1.8795 (half of Im.φ
  3.759); the chief ray traced with the printed aspheres is lost above about 50 degrees.
