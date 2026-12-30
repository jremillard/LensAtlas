# Zoom lens, 6 elements, 6.45 to 18.59 mm, f/2.65 to 5

- lens: US7339749B2/example-4
- source: US7339749B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.45 to 18.59
- f_number: 2.65 to 5
- half_field_deg: 31.593 to 11.388
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation and Olympus Imaging Corp. from the patent "Zoom lens and imaging
system incorporating it". It has 6 elements and 5 aspheric surfaces. The focal length is 6.45 to
18.59 mm at f/2.65 to 5, with a half field of 31.59 to 11.39 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 6.45 | 2.65 | 31.593 | 13.63 | 5.48 | 1.96 |
| 2 | 11.02 | 3.53 | 18.767 | 6.33 | 10.41 | 1.57 |
| 3 | 18.59 | 5 | 11.388 | 2.1 | 18.01 | 0.98 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 600 | 0.9 | 1.83481 / 42.71 | element 1 |
| 2 | 6.464 | 2.09 | air |  |
| 3 | 25.787 | 2.29 | 1.82114 / 24.06 | element 2, asphere |
| 4 | -72.532 | d4 | air | asphere |
| 5 | infinity | 0.52 | air | stop |
| 6 | 9.186 | 2.1 | 1.58913 / 61.25 | element 3, asphere |
| 7 | -16.117 | 0.1 | air | asphere |
| 8 | 4.7 | 2.01 | 1.60311 / 60.64 | element 4 |
| 9 | 7.781 | 0.7 | 1.84666 / 23.78 | element 5 |
| 10 | 3.277 | d10 | air |  |
| 11 | -76.478 | 2.3 | 1.52542 / 55.78 | element 6 |
| 12 | -8.749 | d12 | air | asphere |
| 13 | infinity | 0.96 | 1.54771 / 62.84 |  |
| 14 | infinity | 0.6 | air |  |
| 15 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 4.269 | -1.87599E-04 | 7.64679E-07 | -1.5978E-07 | -3.77931E-09 | 0 |
| 4 | 0 | -4.24687E-04 | 2.52348E-06 | -7.16449E-07 | 2.59036E-08 | -5.82742E-10 |
| 6 | 2.867 | -8.17109E-04 | -2.79925E-05 | -1.75116E-06 | 0 | 0 |
| 7 | 8.841 | 3.16055E-04 | -2.51075E-05 | 1.10436E-07 | 0 | 0 |
| 12 | 0 | 5.9569E-04 | -1.46363E-05 | 2.97205E-07 | 1.48953E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.45 | mm | 0.0258 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 11.02 | mm | 0.0441 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 18.59 | mm | 0.0744 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
