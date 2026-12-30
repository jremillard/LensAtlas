# Zoom lens, 9 elements, 18.2 to 44 mm, f/3.6 to 5.32

- lens: US8982476B2/example-6
- source: US8982476B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.2 to 44
- f_number: 3.6 to 5.32
- half_field_deg: 36.89 to 18.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 9 elements and one aspheric surface. The focal length is 18.2 to 44 mm at f/3.6 to
5.32, with a half field of 36.89 to 18.45 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d8 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 18.2 | 3.6 | 36.89 | 44.97 | 1 | 1.5 | 11.26 | 19.77 |
| 2 | 24 | 3.96 | 36.89 | 27.86 | 1.07 | 2.04 | 8.41 | 24.93 |
| 3 | 44 | 5.32 | 18.445 | 4.75 | 1.32 | 3.71 | 3.39 | 38.25 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.192 | 2 | 1.83481 / 42.7 | element 1 |
| 2 | 20.779 | 8.32 | air |  |
| 3 | 392.86 | 1.1 | 1.7725 / 49.6 | element 2 |
| 4 | 31.282 | 2.59 | air |  |
| 5 | 29.503 | 3.38 | 1.84666 / 23.8 | element 3 |
| 6 | 62.162 | d6 | air |  |
| 7 | 21.91 | 5.14 | 1.6968 / 55.5 | element 4 |
| 8 | -128.457 | d8 | air |  |
| 9 | infinity | 1 | air | stop |
| 10 | 26.166 | 1.23 | 1.72916 / 54.7 | element 5 |
| 11 | 39.285 | 0.12 | air |  |
| 12 | 19.423 | 2.11 | 1.51633 / 64.1 | element 6 |
| 13 | -31.921 | 0.8 | 1.84666 / 23.8 | element 7 |
| 14 | 66.357 | d14 | air |  |
| 15 | 143.428 | 0.7 | 1.51633 / 64.1 | element 8 |
| 16 | 13.723 | d16 | air |  |
| 17 | -186.017 | 3 | 1.69895 / 30.1 | element 9 |
| 18 | -49.357 | d18 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 |
|---|---|---|---|---|---|---|
| 18 | 0 | 3.4776E-05 | -2.9562E-09 | 2.636E-09 | -2.9532E-11 | 1.1023E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.2 | mm | 0.0728 | printed | lens table of Example 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 19.77 | mm | 0.0791 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 24 | mm | 0.096 | printed | lens table of Example 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 24.93 | mm | 0.0997 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 44 | mm | 0.176 | printed | lens table of Example 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 38.25 | mm | 0.153 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
