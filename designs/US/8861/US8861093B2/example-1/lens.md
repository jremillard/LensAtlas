# Zoom lens, 6 elements, 5.15 to 24.23 mm, f/2.83 to 7.1

- lens: US8861093B2/example-1
- source: US8861093B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.15 to 24.23
- f_number: 2.83 to 7.1
- half_field_deg: 32.91 to 9.09
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with the same". It has 6 elements and 4 aspheric surfaces. The focal length is 5.15 to 24.23 mm at
f/2.83 to 7.1, with a half field of 32.91 to 9.09 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 5.15 | 2.83 | 32.91 | 16.71 | 5 | 2.75 |
| 2 | 14.58 | 4.94 | 14.89 | 3.39 | 14.12 | 2.52 |
| 3 | 24.23 | 7.1 | 9.09 | 0.47 | 23.19 | 2.34 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -244 | 0.7 | 1.84954 / 40.1 | element 1, asphere |
| 2 | 7.4 | 1.88 | air | asphere |
| 3 | 9.022 | 1.45 | 1.92286 / 18.9 | element 2 |
| 4 | 13.95 | d4 | air |  |
| 5 | 6.285 | 1.35 | 1.62263 / 58.2 | element 3, asphere |
| 6 | -21.918 | 0.28 | air | asphere |
| 7 | infinity | -0.18 | air | stop |
| 8 | 11.3 | 2.1 | 1.804 / 46.6 | element 4 |
| 9 | -4.98 | 0.4 | 1.64769 / 33.8 | element 5 |
| 10 | 3.67 | d10 | air |  |
| 11 | 67.232 | 1.55 | 1.6968 / 55.5 | element 6 |
| 12 | -17.5 | d12 | air |  |
| 13 | infinity | 0.95 | 1.51633 / 64.1 |  |
| 14 | infinity | 0.78 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 1.27407E-04 | 3.26078E-06 | -1.64099E-07 | 2.83084E-09 | -1.72672E-11 |
| 2 | -0.219503 | 1.62728E-04 | 1.06193E-05 | -2.48633E-07 | 1.45984E-09 | 6.10273E-11 |
| 5 | 0.569257 | -1.14859E-03 | -4.99588E-05 | -1.33037E-06 | -3.24329E-08 | 0 |
| 6 | 5.33718 | 3.99345E-04 | -2.60507E-05 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.15 | mm | 0.0206 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.78 | mm | 0.0087 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 14.58 | mm | 0.0583 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.78 | mm | 0.016 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 24.23 | mm | 0.0969 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.78 | mm | 0.0121 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
