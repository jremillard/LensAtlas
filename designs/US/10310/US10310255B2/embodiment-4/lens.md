# Zoom lens, 13 elements, 15.45 to 72.8 mm, f/2.06 to 5.04

- lens: US10310255B2/embodiment-4
- source: US10310255B2
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.45 to 72.8
- f_number: 2.06 to 5.04
- half_field_deg: 35.79 to 10.63
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 13 elements and 5 aspheric surfaces. The focal length is 15.45 to 72.8
mm at f/2.06 to 5.04, with a half field of 35.79 to 10.63 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 17 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d17 | d20 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 15.45 | 2.06 | 35.79 | 1.07 | 26.32 | 3 | 5.29 | 2.75 | 7.28 |
| 2 | 32.76 | 4 | 22.63 | 6.74 | 8.38 | 7.89 | 2.8 | 2.59 | 16.79 |
| 3 | 72.8 | 5.04 | 10.63 | 29.5 | 0.3 | 10.84 | 4.19 | 2.5 | 24.26 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.712 | 1.4 | 1.92286 / 18.9 | element 1 |
| 2 | 45.17 | 5.03 | 1.7725 / 49.6 | element 2 |
| 3 | 722.3 | d3 | air |  |
| 4 | 5825.642 | 1.1 | 1.83481 / 42.7 | element 3 |
| 5 | 15.973 | 7.67 | air |  |
| 6 | -34.362 | 0.9 | 1.72916 / 54.7 | element 4 |
| 7 | 1116.471 | 0.1 | air |  |
| 8 | 39.874 | 2.18 | 1.95906 / 17.5 | element 5 |
| 9 | 210.086 | d9 | air |  |
| 10 | 16.017 | 4.34 | 1.7433 / 49.3 | element 6, asphere |
| 11 | 206.851 | 0.47 | air | asphere |
| 12 | 13.055 | 3.4 | 1.497 / 81.5 | element 7 |
| 13 | 35.589 | 0.6 | 1.84666 / 23.8 | element 8 |
| 14 | 10.762 | 1.92 | air |  |
| 15 | 28.934 | 1.88 | 1.55332 / 71.7 | element 9 |
| 16 | -105.959 | 1.4 | air | asphere |
| 17 | infinity | d17 | air | stop |
| 18 | 65.875 | 0.8 | 1.85135 / 40.1 | element 10, asphere |
| 19 | 17.641 | 1.11 | 1.80809 / 22.8 | element 11 |
| 20 | 27.098 | d20 | air |  |
| 21 | 28.494 | 3.88 | 1.6968 / 55.5 | element 12 |
| 22 | -38.147 | d22 | air |  |
| 23 | -27.169 | 1.2 | 1.85135 / 40.1 | element 13 |
| 24 | -160.238 | d24 | air | asphere |
| 25 | infinity | 1.03 | 1.51633 / 64.1 |  |
| 26 | infinity | 1.49 | air |  |
| 27 | infinity | 0.92 | 1.51633 / 64.1 |  |
| 28 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | -3.11993E-06 | -1.04135E-08 | 3.77325E-10 | 0 |
| 11 | 0 | 2.38275E-05 | -6.90804E-09 | 0 | 0 |
| 16 | 0 | 3.00443E-05 | 9.1974E-09 | 1.16771E-08 | 0 |
| 18 | 0 | -6.91808E-06 | 3.15669E-07 | -3.00652E-09 | 0 |
| 24 | 0 | -5.8681E-06 | 7.17359E-08 | -2.50306E-10 | -8.26182E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.45 | mm | 0.0618 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 32.76 | mm | 0.131 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 72.8 | mm | 0.291 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
