# Zoom lens, 12 elements, 16.27 to 76.8 mm, f/2.47 to 4.82

- lens: US10310255B2/table-1
- source: US10310255B2
- example: Table 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.27 to 76.8
- f_number: 2.47 to 4.82
- half_field_deg: 34.88 to 10.09
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 12 elements and 8 aspheric surfaces. The focal length is 16.27 to 76.8
mm at f/2.47 to 4.82, with a half field of 34.88 to 10.09 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d18 | d20 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 16.27 | 2.47 | 34.88 | 0.93 | 24.25 | 3 | 6.68 | 5.6 | 3 |
| 2 | 35.14 | 3.61 | 21.24 | 8.87 | 10.03 | 6.39 | 7.61 | 3.66 | 9.5 |
| 3 | 76.8 | 4.82 | 10.09 | 21.93 | 0.5 | 10.92 | 9.22 | 2.63 | 13.26 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.29 | 1.2 | 1.95906 / 17.5 | element 1 |
| 2 | 35.151 | 4.66 | 1.7725 / 49.6 | element 2 |
| 3 | 357.66 | d3 | air |  |
| 4 | 356.906 | 1.5 | 1.85135 / 40.1 | element 3, asphere |
| 5 | 16.592 | 5.8 | air | asphere |
| 6 | -37.125 | 1 | 1.6968 / 55.5 | element 4 |
| 7 | 67.818 | 0.1 | air |  |
| 8 | 29.865 | 2.05 | 1.95906 / 17.5 | element 5 |
| 9 | 101.594 | d9 | air |  |
| 10 | 18.963 | 1.76 | 1.85135 / 40.1 | element 6, asphere |
| 11 | 48.957 | 0.3 | air | asphere |
| 12 | 11.636 | 4.03 | 1.497 / 81.5 | element 7 |
| 13 | -76.754 | 0.3 | air |  |
| 14 | 23.795 | 0.8 | 2.001 / 29.1 | element 8 |
| 15 | 9.332 | 0.88 | air |  |
| 16 | 16.103 | 1.8 | 1.55332 / 71.7 | element 9 |
| 17 | -163.434 | 0.8 | air | asphere |
| 18 | infinity | d18 | air | stop |
| 19 | 931.557 | 1 | 1.85135 / 40.1 | element 10, asphere |
| 20 | 26.253 | d20 | air | asphere |
| 21 | 65.068 | 3.33 | 1.744 / 44.8 | element 11 |
| 22 | -22.74 | d22 | air |  |
| 23 | -17.214 | 1.3 | 1.6935 / 53.2 | element 12 |
| 24 | -182.046 | d24 | air | asphere |
| 25 | infinity | 1.03 | 1.51633 / 64.1 |  |
| 26 | infinity | 1.49 | air |  |
| 27 | infinity | 0.92 | 1.51633 / 64.1 |  |
| 28 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -2.40692E-06 | 3.60609E-08 | -1.97094E-10 | 3.38368E-13 |
| 5 | 0 | 7.32208E-06 | 6.49797E-08 | 2.33582E-10 | 6.4187E-13 |
| 10 | 0 | -3.79789E-06 | -9.11913E-08 | -3.88973E-10 | 0 |
| 11 | 0 | 3.76884E-05 | 0 | 0 | 0 |
| 17 | 0 | 4.20034E-06 | -2.07222E-07 | 1.60552E-08 | 0 |
| 19 | 0 | 6.13111E-05 | -3.40689E-06 | 4.89211E-08 | -4.30254E-10 |
| 20 | 0 | 9.93069E-05 | -3.63784E-06 | 3.199E-08 | 0 |
| 24 | 0 | -4.78063E-05 | 1.11021E-07 | -6.81571E-10 | 2.57709E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.27 | mm | 0.0651 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 34.88 deg, position 1 | 11.34 | mm | 0.227 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 35.14 | mm | 0.141 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 21.24 deg, position 2 | 13.66 | mm | 0.273 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 76.8 | mm | 0.307 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 10.09 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 9.76059), `ih_2` (calculated 13.2112): the printed height
  is that without distortion.
