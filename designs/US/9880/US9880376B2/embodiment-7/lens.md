# Zoom lens, 16 elements, 10.35 to 39.33 mm, f/2.88 to 4.58

- lens: US9880376B2/embodiment-7
- source: US9880376B2
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.35 to 39.33
- f_number: 2.88 to 4.58
- half_field_deg: 39.2 to 11.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 16 elements and 3 aspheric surfaces. The focal length is 10.35 to 39.33
mm at f/2.88 to 4.58, with a half field of 39.2 to 11.5 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d25 | d29 | d31 |
|---|---|---|---|---|---|---|---|---|
| 1 | 10.35 | 2.88 | 39.2 | 1.4 | 16.5 | 2.97 | 3.49 | 5.36 |
| 2 | 27.13 | 3.98 | 17 | 17.99 | 4.72 | 7.76 | 7.46 | 8.45 |
| 3 | 39.33 | 4.58 | 11.5 | 24.6 | 3.13 | 7.55 | 15.25 | 6.61 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.507 | 1.39 | 1.95906 / 17.5 | element 1 |
| 2 | 48.745 | 2.25 | 1.497 / 81.5 | element 2 |
| 3 | 100.054 | 0.17 | air |  |
| 4 | 36.804 | 4.41 | 1.456 / 90.3 | element 3 |
| 5 | 60665.398 | d5 | air |  |
| 6 | -273.625 | 0.69 | 1.95375 / 32.3 | element 4 |
| 7 | 11.228 | 5.2 | air |  |
| 8 | -22.616 | 0.69 | 1.59282 / 68.6 | element 5 |
| 9 | 32.413 | 0.18 | air |  |
| 10 | 24.039 | 1.93 | 1.95906 / 17.5 | element 6 |
| 11 | -1004.47 | d11 | air |  |
| 12 | infinity | 2.55 | air | stop |
| 13 | 14.613 | 2.26 | 1.883 / 40.8 | element 7, asphere |
| 14 | 160.938 | 3.06 | air | asphere |
| 15 | 25.798 | 0.75 | 1.92286 / 20.9 | element 8 |
| 16 | 10.948 | 1.67 | air |  |
| 17 | 14.455 | 2.21 | 1.56907 / 71.3 | element 9 |
| 18 | -21.884 | 1.13 | air |  |
| 19 | -66.695 | 0.6 | 1.54814 / 45.8 | element 10 |
| 20 | 22.552 | 0.45 | air |  |
| 21 | 115.159 | 1.41 | 1.741 / 52.6 | element 11, asphere |
| 22 | 76.806 | 1.75 | air |  |
| 23 | 26.058 | 0.6 | 1.72 / 50.2 | element 12 |
| 24 | 13.919 | 2.46 | 1.59282 / 68.6 | element 13 |
| 25 | -98.855 | d25 | air |  |
| 26 | -73.67 | 0.74 | 1.60323 / 42.5 | element 14 |
| 27 | 31.284 | 0.77 | air |  |
| 28 | 72.974 | 1.05 | 2.001 / 29.1 | element 15 |
| 29 | 372.494 | d29 | air |  |
| 30 | 16.692 | 3.28 | 1.497 / 81.5 | element 16 |
| 31 | 78.357 | d31 | air |  |
| 32 | infinity | 3.8 | 1.51633 / 64.1 |  |
| 33 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | -0.384955 | 6.19189E-06 | 1.39029E-07 | -4.48947E-09 |
| 14 | 406.61 | 2.81417E-05 | 4.04992E-08 | -8.33981E-09 |
| 21 | -104.071 | -2.47251E-05 | 9.50983E-08 | -8.10456E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.35 | mm | 0.0414 | printed | lens table of Embodiment 7 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 8.87 | mm | 0.0355 | printed | lens table of Embodiment 7 in text.md |
| ih_1 | image height of the chief ray, magnitude | 39.2 deg, position 1 | 6.8 | mm | 0.136 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 27.13 | mm | 0.109 | printed | lens table of Embodiment 7 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 11.96 | mm | 0.0478 | printed | lens table of Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 39.33 | mm | 0.157 | printed | lens table of Embodiment 7 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 10.11 | mm | 0.0404 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
