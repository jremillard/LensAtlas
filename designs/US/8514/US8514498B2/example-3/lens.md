# Zoom lens, 10 elements, 3.82 to 44.24 mm, f/1.66 to 2.64

- lens: US8514498B2/example-3
- source: US8514498B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.82 to 44.24
- f_number: 1.66 to 2.64
- half_field_deg: 33.25 to 2.86
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus having the
zoom lens". It has 10 elements and 3 aspheric surfaces. The focal length is 3.82 to 44.24 mm at
f/1.66 to 2.64, with a half field of 33.25 to 2.86 degrees. The table gives 3 positions.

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
| 1 | 3.82 | 1.66 | 33.25 | 0.5 | 15.74 | 6.68 | 3.56 |
| 2 | 12.58 | 2.09 | 10.12 | 9.43 | 6.81 | 3.63 | 6.61 |
| 3 | 44.24 | 2.64 | 2.86 | 15.14 | 1.1 | 6.8 | 3.44 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.618 | 0.95 | 1.84666 / 23.9 | element 1 |
| 2 | 18.65 | 4.7 | 1.63854 / 55.4 | element 2 |
| 3 | -116.689 | 0.17 | air |  |
| 4 | 17.405 | 2.55 | 1.83481 / 42.7 | element 3 |
| 5 | 57.484 | d5 | air |  |
| 6 | 122.438 | 0.55 | 1.883 / 40.8 | element 4 |
| 7 | 6.21 | 1.91 | air |  |
| 8 | -14.456 | 0.55 | 1.7725 / 49.6 | element 5 |
| 9 | 8.26 | 0.81 | air |  |
| 10 | 10.327 | 1.56 | 1.94595 / 18 | element 6 |
| 11 | 52.16 | d11 | air |  |
| 12 | infinity | 0.9 | air | stop |
| 13 | 7.14 | 2.99 | 1.58313 / 59.4 | element 7, asphere |
| 14 | -62.269 | 0.13 | air | asphere |
| 15 | 7.847 | 0.55 | 1.84666 / 23.9 | element 8 |
| 16 | 5.6 | d16 | air |  |
| 17 | 12.179 | 2.93 | 1.55332 / 71.7 | element 9, asphere |
| 18 | -6.735 | 0.5 | 1.84666 / 23.8 | element 10 |
| 19 | -11.586 | d19 | air |  |
| 20 | infinity | 1.86 | 1.51633 / 64.1 |  |
| 21 | infinity | 4.06 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 13 | -1.59521 | 2.906E-04 | 0 | 9.5473E-05 | 0 | -4.48927E-06 | 0 | 6.51546E-08 |
| 14 | -96.07 | -7.17152E-06 | 0 | 3.72875E-05 | 0 | -3.93169E-06 | 0 | 7.41615E-08 |
| 17 | 0.147662 | 0 | -2.27188E-04 | 0 | 2.28843E-05 | 0 | -2.26984E-06 | 0 |

| surface | A10 |
|---|---|
| 13 | 0 |
| 14 | 0 |
| 17 | 8.48915E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.82 | mm | 0.0153 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 8.85 | mm | 0.0354 | printed | lens table of Example 3 in text.md |
| ih_1 | image height of the chief ray, magnitude | 33.25 deg, position 1 | 2.25 | mm | 0.045 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 12.58 | mm | 0.0503 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 11.89 | mm | 0.0476 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 44.24 | mm | 0.177 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 8.72 | mm | 0.0349 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
