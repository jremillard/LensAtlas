# Zoom lens, 23 elements, 14 to 40 mm, f/2.8

- lens: US8879164B2/embodiment-1
- source: US8879164B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 23
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14 to 40
- f_number: 2.8
- half_field_deg: 48 to 24
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 23 elements and one aspheric surface. The focal length is 14 to 40 mm at f/2.8,
with a half field of 48 to 24 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 30 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d17 | d24 | d29 |
|---|---|---|---|---|---|---|
| 1 | 14 | 2.8 | 48 | 2.31 | 29.18 | 9.32 |
| 2 | 21 | 2.8 | 24 | 16.93 | 21.91 | 1.97 |
| 3 | 40 | 2.8 | 24 | 27.94 | 2.34 | 10.53 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 98.70007 | 2.5 | 1.772499 / 49.6 | element 1, asphere |
| 2 | 29.62727 | 16.26062 | air |  |
| 3 | 64.4291 | 2 | 1.772499 / 49.6 | element 2 |
| 4 | 32.65886 | 18.0766 | air |  |
| 5 | -52.68987 | 2 | 1.58913 / 61.14 | element 3 |
| 6 | -270.2292 | 1.49474 | air |  |
| 7 | 76.4855 | 5.60617 | 1.92286 / 18.9 | element 4 |
| 8 | 243.28386 | 4.02023 | air |  |
| 9 | 4668.02554 | 8.22678 | 1.48749 / 70.23 | element 5 |
| 10 | -66.46589 | 5.36022 | air |  |
| 11 | -622.14337 | 2 | 1.84666 / 23.78 | element 6 |
| 12 | 47.28994 | 12.39326 | 1.48749 / 70.23 | element 7 |
| 13 | -122.23105 | 0.15 | air |  |
| 14 | 118.96805 | 11.02578 | 1.496999 / 81.54 | element 8 |
| 15 | -58.51414 | 0.15 | air |  |
| 16 | 46.98238 | 4.59503 | 1.772499 / 49.6 | element 9 |
| 17 | 114.7683 | d17 | air |  |
| 18 | 10396.90306 | 1.2 | 1.754998 / 52.32 | element 10 |
| 19 | 25.16697 | 4.86194 | air |  |
| 20 | -153.4395 | 1.2 | 1.496999 / 81.54 | element 11 |
| 21 | 25.42462 | 5.07329 | 1.784696 / 26.29 | element 12 |
| 22 | -4324.64113 | 3.34835 | air |  |
| 23 | -39.81518 | 1.2 | 1.834 / 37.16 | element 13 |
| 24 | -195.14536 | d24 | air |  |
| 25 | 142.25721 | 2.95792 | 1.729157 / 54.68 | element 14 |
| 26 | -97.37703 | 0.2 | air |  |
| 27 | 60.7567 | 5.0452 | 1.496999 / 81.54 | element 15 |
| 28 | -40.26471 | 1.4 | 1.834 / 37.16 | element 16 |
| 29 | -143.7957 | d29 | air |  |
| 30 | infinity | 1.39957 | air | stop |
| 31 | 85.08699 | 4.36998 | 1.761821 / 26.52 | element 17 |
| 32 | -36.74762 | 1.5 | 1.720467 / 34.7 | element 18 |
| 33 | 65.96749 | 10.69231 | air |  |
| 34 | 112.13875 | 1.5 | 1.834 / 37.16 | element 19 |
| 35 | 41.64594 | 5.81919 | 1.496999 / 81.54 | element 20 |
| 36 | -50.62143 | 7.77569 | air |  |
| 37 | 36.34485 | 5.6886 | 1.496999 / 81.54 | element 21 |
| 38 | -31.99802 | 1.5 | 1.834 / 37.16 | element 22 |
| 39 | 34.59932 | 5.00023 | air |  |
| 40 | 40.76716 | 6.6481 | 1.48749 / 70.23 | element 23 |
| 41 | -44.04308 | 40 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 2.23037E-06 | -6.4154E-10 | 4.30245E-13 | -1.45017E-16 | 3.57965E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14 | mm | 0.056 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 40 | mm | 0.16 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 21 | mm | 0.084 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 40 | mm | 0.16 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 40 | mm | 0.16 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 40 | mm | 0.16 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
