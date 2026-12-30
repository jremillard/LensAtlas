# Zoom lens, 15 elements, 14.36 to 139.5 mm, f/3.52 to 4.46

- lens: US7116487B2/example-3
- source: US7116487B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.36 to 139.5
- f_number: 3.52 to 4.46
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image pickup system". It has 15 elements and 4
aspheric surfaces. The focal length is 14.36 to 139.5 mm at f/3.52 to 4.46. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d22 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 14.36 | 3.52 | not given | 0.97 | 15.4 | 1 | 11.17 | 2.2 |
| 2 | 40 | 4.37 | not given | 15.78 | 5.61 | 10.9 | 8.68 | 19.88 |
| 3 | 139.5 | 4.46 | not given | 40 | 1.21 | 26.6 | 3.48 | 8.56 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 98.486 | 1.7 | 1.80518 / 25.42 | element 1 |
| 2 | 48.098 | 9.5 | 1.497 / 81.54 | element 2 |
| 3 | -449.337 | 0.1 | air |  |
| 4 | 41.194 | 5.95 | 1.713 / 53.87 | element 3 |
| 5 | 118.58 | d5 | air |  |
| 6 | 41.612 | 1.5 | 1.72916 / 54.68 | element 4, asphere |
| 7 | 10.021 | 5.66 | air |  |
| 8 | -21.37 | 0.7 | 1.7725 / 49.6 | element 5 |
| 9 | 31.263 | 0.1 | air |  |
| 10 | 25.595 | 3.55 | 1.84666 / 23.78 | element 6 |
| 11 | -23.685 | 1.08 | air |  |
| 12 | -16.841 | 0.7 | 1.7725 / 49.6 | element 7 |
| 13 | -3028.008 | d13 | air |  |
| 14 | infinity | 0.6 | air | stop |
| 15 | 17.225 | 2.75 | 1.61772 / 49.81 | element 8 |
| 16 | -9104.928 | 6.41 | air |  |
| 17 | 27.817 | 5 | 1.497 / 81.54 | element 9, asphere |
| 18 | -14.018 | 0.55 | 1.80518 / 25.42 | element 10 |
| 19 | -33.314 | d19 | air |  |
| 20 | 352.923 | 4.2 | 1.48749 / 70.23 | element 11 |
| 21 | -19.723 | 13.68 | 1.801 / 34.97 | element 12 |
| 22 | -27.952 | d22 | air | asphere |
| 23 | -24.739 | 1.4 | 1.801 / 34.97 | element 13 |
| 24 | 37.589 | 3.25 | 1.84666 / 23.78 | element 14 |
| 25 | -157.09 | 0.1 | air |  |
| 26 | 43.407 | 3.75 | 1.497 / 81.54 | element 15 |
| 27 | -93.811 | d27 | air | asphere |
| 28 | infinity | 2.46 | 1.54771 / 62.84 |  |
| 29 | infinity | 1 | 1.51633 / 64.14 |  |
| 30 | infinity | 0.5 | air |  |
| 31 | infinity | 0.7 | 1.51633 / 64.14 |  |
| 32 | infinity | 1.22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.02356E-05 | 2.95186E-09 | -2.21364E-10 | 1.05286E-12 |
| 17 | 0 | -4.67672E-05 | -1.30812E-07 | 4.52729E-10 | -2.21549E-11 |
| 22 | 0 | 2.27047E-05 | -1.28307E-08 | 4.31712E-11 | -9.83443E-14 |
| 27 | 0 | -4.1104E-05 | 1.1857E-07 | -2.52218E-10 | 2.96812E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.36 | mm | 0.0574 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 40 | mm | 0.16 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 139.5 | mm | 0.558 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
