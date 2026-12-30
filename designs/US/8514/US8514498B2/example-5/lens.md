# Zoom lens, 10 elements, 3.77 to 54.95 mm, f/1.66 to 2.95

- lens: US8514498B2/example-5
- source: US8514498B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.77 to 54.95
- f_number: 1.66 to 2.95
- half_field_deg: 33.58 to 2.31
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus having the
zoom lens". It has 10 elements and 3 aspheric surfaces. The focal length is 3.77 to 54.95 mm at
f/1.66 to 2.95, with a half field of 33.58 to 2.31 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 12 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d16 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 3.77 | 1.66 | 33.58 | 0.5 | 16.74 | 7.86 | 3.85 |
| 2 | 13.29 | 2.14 | 9.63 | 10.04 | 7.2 | 4.14 | 7.56 |
| 3 | 54.95 | 2.95 | 2.31 | 16.14 | 1.1 | 8.63 | 3.07 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.129 | 0.95 | 1.84666 / 23.9 | element 1 |
| 2 | 17.561 | 4.52 | 1.60311 / 60.6 | element 2 |
| 3 | -1112.865 | 0.17 | air |  |
| 4 | 18.476 | 2.77 | 1.83481 / 42.7 | element 3 |
| 5 | 71.073 | d5 | air |  |
| 6 | 84.205 | 0.55 | 1.883 / 40.8 | element 4 |
| 7 | 6.143 | 1.97 | air |  |
| 8 | -13.429 | 0.55 | 1.804 / 46.6 | element 5 |
| 9 | 8.273 | 0.83 | air |  |
| 10 | 10.689 | 1.17 | 2.14352 / 17.8 | element 6 |
| 11 | 34.396 | d11 | air |  |
| 12 | infinity | 0.9 | air | stop |
| 13 | 7.357 | 2.94 | 1.58313 / 59.4 | element 7, asphere |
| 14 | -62.985 | 0.13 | air | asphere |
| 15 | 7.915 | 0.55 | 1.84666 / 23.9 | element 8 |
| 16 | 5.743 | d16 | air |  |
| 17 | 12.872 | 2.84 | 1.55332 / 71.7 | element 9, asphere |
| 18 | -6.735 | 0.5 | 1.84666 / 23.8 | element 10 |
| 19 | -11.712 | d19 | air |  |
| 20 | infinity | 1.86 | 1.51633 / 64.1 |  |
| 21 | infinity | 4.06 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 13 | -1.8004 | 3.13957E-04 | 0 | 1.0085E-04 | 0 | -3.74248E-06 | 0 | 4.73495E-08 |
| 14 | -31.9258 | -3.73458E-05 | 0 | 4.79503E-05 | 0 | -3.1418E-06 | 0 | 4.89477E-08 |
| 17 | 2.4968 | 0 | -3.4572E-04 | 0 | 1.99827E-05 | 0 | -2.02421E-06 | 0 |

| surface | A10 |
|---|---|
| 13 | 0 |
| 14 | 0 |
| 17 | 6.96083E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.77 | mm | 0.0151 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 9.14 | mm | 0.0366 | printed | lens table of Example 5 in text.md |
| ih_1 | image height of the chief ray, magnitude | 33.58 deg, position 1 | 2.25 | mm | 0.045 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 13.29 | mm | 0.0532 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 12.85 | mm | 0.0514 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 54.95 | mm | 0.22 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 8.36 | mm | 0.0334 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
