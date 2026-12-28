# Wide-angle lens, 13 elements, 1 mm, f/2.41

- lens: US8937773B2/example-3
- source: US8937773B2
- example: Example 3, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 13
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.41
- half_field_deg: 61.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Fujifilm Corporation from the patent "Projection lens and projection display
apparatus". It has 13 elements and 4 aspheric surfaces. The focal length is 1 mm at f/2.41, with a
half field of 61.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 23.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 61.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1325.554 | 0.6212 | 1.491 / 57.58 | element 1, asphere |
| 2 | 7.4289 | 3.7707 | air | asphere |
| 3 | 13.1957 | 0.4162 | 1.72342 / 37.95 | element 2 |
| 4 | 4.0341 | 1.4244 | air |  |
| 5 | 7.3256 | 0.3308 | 1.744 / 44.78 | element 3 |
| 6 | 2.8139 | 1.657 | air |  |
| 7 | -8.8437 | 0.7765 | 1.62041 / 60.29 | element 4 |
| 8 | 5.1102 | 1.7161 | air |  |
| 9 | 11.1191 | 1.2424 | 1.8061 / 33.27 | element 5 |
| 10 | infinity | 0.1009 | air |  |
| 11 | 14.5924 | 1.2424 | 1.59551 / 39.24 | element 6 |
| 12 | -8.3081 | 1.006 | air |  |
| 13 | 3.6808 | 1.5189 | 1.56732 / 42.82 | element 7 |
| 14 | -5.6102 | 0.1864 | 1.7725 / 49.6 | element 8 |
| 15 | 1.8069 | 0.0084 | air |  |
| 16 | 1.8255 | 1.2284 | 1.61293 / 37 | element 9 |
| 17 | -4.6624 | 0.0077 | air |  |
| 18 | -4.449 | 0.3106 | 1.90366 / 31.32 | element 10 |
| 19 | 6.4653 | 0.0699 | air |  |
| 20 | 2.7234 | 0.8138 | 1.58313 / 59.46 | element 11, asphere |
| 21 | -3.5848 | 0.0761 | air | asphere |
| 22 | -35.0929 | 0.9318 | 1.80518 / 25.42 | element 12 |
| 23 | 2.3992 | 0.0062 | air | stop |
| 24 | 2.474 | 0.9209 | 1.48749 / 70.23 | element 13 |
| 25 | -2.474 | 3.5719 | air |  |
| 26 | infinity | 0.1631 | 1.51633 / 64.14 |  |
| 27 | infinity | 0.1087 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -11.000009 | 1.934011E-03 | 2.0320427E-03 | -3.0220332E-04 | 2.267534E-06 | 3.2123121E-06 | -2.474699E-07 | 4.1804611E-09 |
| 2 | -6.2638545 | 4.1369731E-03 | 3.3634457E-04 | 6.1041369E-04 | -7.9183717E-05 | -1.1271346E-05 | 7.3177322E-07 | 1.9903577E-07 |
| 20 | 0 | 0 | -4.8692941E-03 | 0 | 9.2232103E-04 | 0 | 1.1796139E-03 | 0 |
| 21 | 0 | 0 | 1.7839421E-02 | 0 | 1.5506364E-03 | 0 | -1.1658453E-03 | 0 |

| surface | A10 | A11 | A12 |
|---|---|---|---|
| 1 | -2.2474383E-09 | 5.2720664E-10 | -2.891857E-11 |
| 2 | -1.8215995E-08 | 0 | 0 |
| 20 | 1.5599362E-03 | 0 | 0 |
| 21 | 3.2966511E-03 | 8.9934583E-10 | -5.9375786E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 3.782 | mm | 0.0151 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 61.5 deg | 1.879 | mm | 0.0376 | printed | TABLE-US-00005 or the text next to it |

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
- No stop is marked in the patent. Surface 23 is used because the printed reduction-side pupil
  distance (-5.098) puts the stop just (0.14 mm) in front of it; with the stop on surface 1 no
  off-axis rays pass. The image height is half the printed image circle diameter.
- **Doubtful value** `ih` (no ray gets through): the printed image height is 1.879 (half of Im.φ
  3.758); the chief ray traced with the printed aspheres is lost above about 50 degrees.
