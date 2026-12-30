# Zoom lens, 14 elements, 1 to 74.4 mm, f/2.02 to 7.39

- lens: US8248704B2/embodiment-3
- source: US8248704B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 74.4
- f_number: 2.02 to 7.39
- half_field_deg: 32.43 to 0.49
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 14 elements and 3 aspheric surfaces. The focal length is 1 to 74.4 mm at
f/2.02 to 7.39, with a half field of 32.43 to 0.49 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d17 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.02 | 32.43 | 0.55 | 14.76 | 0.61 | 4.8 |
| 2 | 12.79 | 2.74 | 2.84 | 11.64 | 3.67 | 4.32 | 1.1 |
| 3 | 74.4 | 7.39 | 0.49 | 14.41 | 0.9 | 0.61 | 4.81 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.759 | 0.58 | 1.84666 / 23.8 | element 1 |
| 2 | 12.014 | 2.03 | 1.497 / 81.5 | element 2 |
| 3 | -199.617 | 0.08 | air |  |
| 4 | 12.129 | 1.3 | 1.804 / 46.6 | element 3 |
| 5 | 34.753 | d5 | air |  |
| 6 | 10.023 | 0.28 | 1.883 / 40.8 | element 4 |
| 7 | 1.565 | 0.72 | air |  |
| 8 | -2.66 | 0.28 | 1.883 / 40.8 | element 5 |
| 9 | 11.367 | 0.08 | air |  |
| 10 | 5.588 | 1.01 | 1.94595 / 18 | element 6 |
| 11 | -12.468 | d11 | air |  |
| 12 | infinity | 0.24 | air | stop |
| 13 | 8.486 | 1.34 | 1.58313 / 59.4 | element 7, asphere |
| 14 | -6.493 | 0.09 | air | asphere |
| 15 | 15.221 | 1.16 | 1.58003 / 59.1 | element 8 |
| 16 | -4.15 | 0.28 | 1.92286 / 18.9 | element 9 |
| 17 | -7.171 | d17 | air |  |
| 18 | -4.928 | 0.73 | 1.70141 / 30.2 | element 10 |
| 19 | -2.78 | 0.39 | 1.58313 / 59.4 | element 11 |
| 20 | 9.155 | d20 | air | asphere |
| 21 | 26.583 | 0.49 | 1.48749 / 70.2 | element 12 |
| 22 | -19.114 | 0.08 | air |  |
| 23 | 3.489 | 0.33 | 1.84666 / 23.8 | element 13 |
| 24 | 2.192 | 0.2 | air |  |
| 25 | 3.212 | 0.62 | 1.6968 / 55.5 | element 14 |
| 26 | -49.216 | 1.1 | air |  |
| 27 | infinity | 1.04 | 1.51633 / 64.2 |  |
| 28 | infinity | 1.02 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -1.25686 | -1.24495E-03 | 2.22124E-04 | -1.85188E-05 | 9.86217E-07 |
| 14 | -1.63632 | -4.61518E-04 | 1.38938E-04 | -5.85542E-06 | 0 |
| 20 | -54.2386 | 4.37219E-03 | -1.63338E-03 | 1.80053E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 12.79 | mm | 0.0512 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 74.4 | mm | 0.298 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 74.8625). The
  patent means something else, or the number was misread.
