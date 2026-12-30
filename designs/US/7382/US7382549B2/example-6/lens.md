# Zoom lens, 9 elements, 6.5 to 62.6 mm, f/2.8 to 4

- lens: US7382549B2/example-6
- source: US7382549B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.5 to 62.6
- f_number: 2.8 to 4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and imaging system incorporating it".
It has 9 elements and 4 aspheric surfaces. The focal length is 6.5 to 62.6 mm at f/2.8 to 4. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 3.6.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 6.5 | 2.8 | not given | 0.8 | 26.4 | 8 | 3.7 |
| 2 | 20.1 | 3.4 | not given | 17.2 | 9.1 | 10.8 | 7.3 |
| 3 | 62.6 | 4 | not given | 26.9 | 1.5 | 26.7 | 3.9 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.32 | 1 | 1.84666 / 23.78 | element 1 |
| 2 | 18.21 | 5.1 | 1.58267 / 46.42 | element 2 |
| 3 | -170.41 | d3 | air |  |
| 4 | -45.4 | 0.9 | 1.883 / 40.76 | element 3 |
| 5 | 11.39 | 3 | air |  |
| 6 | -16.65 | 0.9 | 1.883 / 40.76 | element 4 |
| 7 | 237.3 | 0.3 | air |  |
| 8 | 37.64 | 2.1 | 1.92286 / 20.88 | element 5 |
| 9 | -30.87 | d9 | air |  |
| 10 | infinity | 0.8 | air | stop |
| 11 | 16.54 | 2.2 | 1.6935 / 53.21 | element 6, asphere |
| 12 | -25.07 | 0.2 | air | asphere |
| 13 | 6.16 | 3.2 | 1.497 / 81.54 | element 7 |
| 14 | 16.22 | 0.8 | 1.80518 / 25.42 | element 8 |
| 15 | 4.91 | d15 | air |  |
| 16 | 25.09 | 2.1 | 1.58913 / 61.14 | element 9, asphere |
| 17 | -26.13 | d17 | air | asphere |
| 18 | infinity | 0.9 | 1.54771 / 62.84 |  |
| 19 | infinity | 0.5 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0.519 | -1.8E-04 | -3.29E-06 | 1.9E-07 | -8.64E-09 |
| 12 | 0 | -8.27E-05 | -2.1E-06 | 1.13E-07 | -6.56E-09 |
| 16 | 0 | -9.2E-04 | 2.48E-06 | -2.85E-07 | -4.99E-08 |
| 17 | 0 | -1.08E-03 | 2.08E-05 | -1.4E-06 | 7.26E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.5 | mm | 0.052 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 20.1 | mm | 0.0804 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 62.6 | mm | 0.501 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
