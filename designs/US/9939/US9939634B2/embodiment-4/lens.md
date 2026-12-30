# Zoom lens, 13 elements, 3.7 to 211 mm, f/3.5 to 7.07

- lens: US9939634B2/embodiment-4
- source: US9939634B2
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.7 to 211
- f_number: 3.5 to 7.07
- half_field_deg: 40.66 to 1.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus having
the same". It has 13 elements and 4 aspheric surfaces. The focal length is 3.7 to 211 mm at f/3.5 to
7.07, with a half field of 40.66 to 1.05 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d14 | d20 | d22 | d26 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 3.7 | 3.5 | 40.66 | 0.75 | 31.5 | 14.96 | 2.62 | 1.95 | 9.08 |
| 2 | 7.78 | 4.5 | 26.48 | 1.76 | 12.39 | 10.36 | 3.17 | 7.55 | 13.16 |
| 3 | 211 | 7.07 | 1.05 | 69.76 | 1 | 0.5 | 8.9 | 25.08 | 8.95 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 78.206 | 1.45 | 1.91082 / 35.3 | element 1 |
| 2 | 50.467 | 6.25 | 1.43875 / 94.9 | element 2 |
| 3 | -399.632 | 0.05 | air |  |
| 4 | 47.286 | 3.8 | 1.497 / 81.5 | element 3 |
| 5 | 181.357 | d5 | air |  |
| 6 | 146.744 | 0.75 | 1.883 / 40.8 | element 4 |
| 7 | 8.429 | 4.14 | air |  |
| 8 | 81.073 | 0.6 | 2.001 / 29.1 | element 5 |
| 9 | 22.495 | 1.65 | air |  |
| 10 | -53.291 | 0.6 | 1.883 / 40.8 | element 6 |
| 11 | 53.291 | 0.1 | air |  |
| 12 | 19.117 | 2.25 | 1.95906 / 17.5 | element 7 |
| 13 | 1012.136 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 9.48 | 2.9 | 1.5316 / 55.8 | element 8, asphere |
| 16 | -51.494 | 2.18 | air | asphere |
| 17 | 33.436 | 0.4 | 1.6354 / 23.9 | element 9 |
| 18 | 8.679 | 0.97 | air |  |
| 19 | 21.478 | 2.2 | 1.5316 / 55.8 | element 10, asphere |
| 20 | -20.493 | d20 | air | asphere |
| 21 | -40.801 | 0.7 | 1.5353 / 55.8 | element 11 |
| 22 | 27.732 | d22 | air |  |
| 23 | 24.471 | 2.85 | 1.5316 / 55.8 | element 12 |
| 24 | -17.675 | 0.7 | air |  |
| 25 | -17.443 | 0.5 | 1.6354 / 23.9 | element 13 |
| 26 | -36.514 | d26 | air |  |
| 27 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 28 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 15 | -0.663523 | -7.0849E-05 | -4.03698E-06 | 1.25027E-08 |
| 16 | 0 | -6.30315E-05 | -4.65521E-06 | 5.44848E-08 |
| 19 | 0 | -1.59928E-04 | 8.2088E-07 | -1.06954E-07 |
| 20 | 0 | -1.07073E-04 | 2.49004E-06 | -2.2522E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.7 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 10.11 | mm | 0.0404 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 7.78 | mm | 0.0311 | printed | lens table of Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 14.19 | mm | 0.0568 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 211 | mm | 0.844 | printed | lens table of Embodiment 4 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 9.98 | mm | 0.105 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
