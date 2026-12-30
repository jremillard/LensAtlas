# Zoom lens, 16 elements, 10.31 to 39.16 mm, f/2.4 to 3.84

- lens: US9880376B2/embodiment-3
- source: US9880376B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.31 to 39.16
- f_number: 2.4 to 3.84
- half_field_deg: 38.9 to 11.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 16 elements and 3 aspheric surfaces. The focal length is 10.31 to 39.16
mm at f/2.4 to 3.84, with a half field of 38.9 to 11.5 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d26 | d30 | d32 |
|---|---|---|---|---|---|---|---|---|
| 1 | 10.31 | 2.4 | 38.9 | 0.85 | 23.17 | 1.82 | 5.08 | 3.01 |
| 2 | 22.74 | 3.33 | 19.8 | 12.05 | 7.01 | 2.64 | 7.94 | 7.39 |
| 3 | 39.16 | 3.84 | 11.5 | 26.34 | 2.53 | 1.82 | 4.74 | 15.95 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.699 | 1.29 | 2.00069 / 25.5 | element 1 |
| 2 | 48.638 | 2.22 | 1.497 / 81.5 | element 2 |
| 3 | 115.615 | 0.17 | air |  |
| 4 | 39.55 | 3.44 | 1.497 / 81.5 | element 3 |
| 5 | 345.681 | d5 | air |  |
| 6 | -530.324 | 0.8 | 2.0033 / 28.3 | element 4 |
| 7 | 12.541 | 4.9 | air |  |
| 8 | -28.125 | 0.68 | 1.53775 / 74.7 | element 5 |
| 9 | 41.668 | 0.29 | air |  |
| 10 | 25.897 | 2.27 | 1.95906 / 17.5 | element 6 |
| 11 | -1354.956 | d11 | air |  |
| 12 | infinity | 2.55 | air | stop |
| 13 | 14.421 | 2.6 | 1.883 / 40.8 | element 7, asphere |
| 14 | 124.769 | 3.35 | air | asphere |
| 15 | 37.704 | 0.6 | 1.84666 / 23.8 | element 8 |
| 16 | 10.974 | 0.3 | air |  |
| 17 | 13.112 | 2.88 | 1.56907 / 71.3 | element 9 |
| 18 | -24.623 | 0.17 | air |  |
| 19 | -56.698 | 0.75 | 1.54814 / 45.8 | element 10 |
| 20 | 17.421 | 0.81 | air |  |
| 21 | 73.621 | 1.49 | 1.883 / 40.8 | element 11, asphere |
| 22 | 71.695 | 1.51 | air |  |
| 23 | 16.259 | 3.32 | 1.56907 / 71.3 | element 12 |
| 24 | -12.559 | 0.34 | air |  |
| 25 | -11.758 | 0.75 | 1.7859 / 44.2 | element 13 |
| 26 | -29.598 | d26 | air |  |
| 27 | 679.067 | 0.6 | 1.757 / 47.8 | element 14 |
| 28 | 21.577 | 1.59 | air |  |
| 29 | 46.498 | 1.37 | 1.90366 / 31.3 | element 15 |
| 30 | -141.491 | d30 | air |  |
| 31 | -174.01 | 0.58 | 1.69895 / 30.1 | element 16 |
| 32 | 711.809 | d32 | air |  |
| 33 | infinity | 3.8 | 1.51633 / 64.1 |  |
| 34 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | 0.397031 | -2.96707E-05 | 7.00951E-08 | -2.29304E-09 |
| 14 | 16.3357 | 2.62704E-05 | 2.77825E-07 | -2.52376E-09 |
| 21 | -75.5889 | 2.3238E-06 | 2.61899E-07 | -6.88004E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.31 | mm | 0.0412 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.52 | mm | 0.0261 | printed | lens table of Embodiment 3 in text.md |
| ih_1 | image height of the chief ray, magnitude | 38.9 deg, position 1 | 6.8 | mm | 0.136 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 22.74 | mm | 0.091 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 10.89 | mm | 0.0436 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 39.16 | mm | 0.157 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 19.45 | mm | 0.0778 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
