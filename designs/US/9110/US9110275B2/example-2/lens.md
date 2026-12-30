# Zoom lens, 13 elements, 4.28 to 155.93 mm, f/3.5 to 5.98

- lens: US9110275B2/example-2
- source: US9110275B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.28 to 155.93
- f_number: 3.5 to 5.98
- half_field_deg: 37.94 to 1.42
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image-pickup apparatus". It has
13 elements and 2 aspheric surfaces. The focal length is 4.28 to 155.93 mm at f/3.5 to 5.98, with a
half field of 37.94 to 1.42 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d19 | d21 | d24 | d26 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.28 | 3.5 | 37.94 | 0.78 | 30.35 | 8.46 | 2.31 | 4.99 | 6.92 | 0.992218 |
| 2 | 15.18 | 5.1 | 14.32 | 15.31 | 9.97 | 1 | 8.73 | 5.76 | 11.36 | 0.999287 |
| 3 | 155.93 | 5.98 | 1.42 | 57.64 | 0.67 | 0.51 | 12.04 | 16.95 | 3.46 | 1.004977 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 101.345 | 1.3 | 1.8061 / 33.3 | element 1 |
| 2 | 44.493 | 4.42 | 1.497 / 81.5 | element 2 |
| 3 | -662.408 | 0.18 | air |  |
| 4 | 43.94 | 3.37 | 1.60311 / 60.6 | element 3 |
| 5 | 226.909 | d5 | air |  |
| 6 | 109.716 | 0.7 | 1.83481 / 42.7 | element 4 |
| 7 | 8.246 | 4.77 | air |  |
| 8 | -30.746 | 0.55 | 1.7725 / 49.6 | element 5 |
| 9 | 26.068 | 0.2 | air |  |
| 10 | 16.39 | 2.03 | 1.92286 / 18.9 | element 6 |
| 11 | 80.095 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 9.541 | 2.97 | 1.55332 / 71.7 | element 7, asphere |
| 14 | -71.659 | 2.11 | air | asphere |
| 15 | 26.228 | 0.55 | 1.64769 / 33.8 | element 8 |
| 16 | 8.806 | 0.28 | air |  |
| 17 | 12.44 | 0.5 | 1.84666 / 23.9 | element 9 |
| 18 | 9.693 | 1.95 | 1.51633 / 64.1 | element 10 |
| 19 | -29.718 | d19 | air |  |
| 20 | -64.279 | 0.7 | 1.48749 / 70.2 | element 11 |
| 21 | 13.344 | d21 | air |  |
| 22 | 17.732 | 3.16 | 1.83481 / 42.7 | element 12 |
| 23 | -23.651 | 0.45 | 1.94595 / 18 | element 13 |
| 24 | -74.771 | d24 | air |  |
| 25 | infinity | 0.6 | 1.51633 / 64.1 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -0.242569 | -1.78992E-05 | 2.26841E-06 | -3.93121E-08 | 2.62605E-10 |
| 14 | 118.875 | 1.72065E-04 | 2.637E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.28 | mm | 0.0171 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 15.18 | mm | 0.0607 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 155.93 | mm | 0.624 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1 | mm | 0.078 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
