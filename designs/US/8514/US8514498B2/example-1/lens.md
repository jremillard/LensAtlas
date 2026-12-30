# Zoom lens, 10 elements, 3.82 to 44.2 mm, f/1.66 to 2.59

- lens: US8514498B2/example-1
- source: US8514498B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.82 to 44.2
- f_number: 1.66 to 2.59
- half_field_deg: 33.23 to 2.86
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus having the
zoom lens". It has 10 elements and 3 aspheric surfaces. The focal length is 3.82 to 44.2 mm at
f/1.66 to 2.59, with a half field of 33.23 to 2.86 degrees. The table gives 3 positions.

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
| 1 | 3.82 | 1.66 | 33.23 | 0.5 | 15.74 | 6.55 | 3.54 |
| 2 | 12.68 | 2.09 | 10.04 | 9.43 | 6.81 | 3.48 | 6.6 |
| 3 | 44.2 | 2.59 | 2.86 | 15.14 | 1.1 | 6.59 | 3.49 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 66.001 | 0.95 | 1.84666 / 23.9 | element 1 |
| 2 | 18.685 | 4.7 | 1.63854 / 55.4 | element 2 |
| 3 | -114.064 | 0.17 | air |  |
| 4 | 17.467 | 2.55 | 1.83481 / 42.7 | element 3 |
| 5 | 57.96 | d5 | air |  |
| 6 | 56.26 | 0.55 | 1.883 / 40.8 | element 4 |
| 7 | 6.522 | 1.78 | air |  |
| 8 | -13.053 | 0.55 | 1.7725 / 49.6 | element 5 |
| 9 | 7.582 | 0.86 | air |  |
| 10 | 9.936 | 1.28 | 1.94595 / 18 | element 6 |
| 11 | 39.954 | d11 | air |  |
| 12 | infinity | 0.9 | air | stop |
| 13 | 7.121 | 3.02 | 1.58313 / 59.4 | element 7, asphere |
| 14 | -61.804 | 0.13 | air | asphere |
| 15 | 7.812 | 0.55 | 1.84666 / 23.9 | element 8 |
| 16 | 5.584 | d16 | air |  |
| 17 | 12.076 | 2.8 | 1.55332 / 71.7 | element 9, asphere |
| 18 | -6.753 | 0.5 | 1.84666 / 23.8 | element 10 |
| 19 | -11.481 | d19 | air |  |
| 20 | infinity | 1.86 | 1.51633 / 64.1 |  |
| 21 | infinity | 4.07 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 13 | -1.59514 | 2.75629E-04 | 0 | 9.42978E-05 | 0 | -4.41243E-06 | 0 | 6.41615E-08 |
| 14 | -96.2756 | -3.00943E-05 | 0 | 3.69027E-05 | 0 | -3.82587E-06 | 0 | 7.15431E-08 |
| 17 | 0.385078 | 0 | -2.60194E-04 | 0 | 2.39315E-05 | 0 | -2.4222E-06 | 0 |

| surface | A10 |
|---|---|
| 13 | 0 |
| 14 | 0 |
| 17 | 9.16438E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.82 | mm | 0.0153 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 8.83 | mm | 0.0353 | printed | lens table of Example 1 in text.md |
| ih_1 | image height of the chief ray, magnitude | 33.23 deg, position 1 | 2.25 | mm | 0.045 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 12.68 | mm | 0.0507 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 11.9 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 44.2 | mm | 0.177 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 8.79 | mm | 0.0352 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
