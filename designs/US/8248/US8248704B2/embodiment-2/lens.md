# Zoom lens, 14 elements, 1 to 67.2 mm, f/2.02 to 6.53

- lens: US8248704B2/embodiment-2
- source: US8248704B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 67.2
- f_number: 2.02 to 6.53
- half_field_deg: 32.43 to 0.54
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 14 elements and 3 aspheric surfaces. The focal length is 1 to 67.2 mm at
f/2.02 to 6.53, with a half field of 32.43 to 0.54 degrees. The table gives 3 positions.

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
| 1 | 1 | 2.02 | 32.43 | 0.63 | 14.59 | 0.4 | 4.74 |
| 2 | 12.39 | 2.75 | 2.94 | 11.46 | 3.76 | 4.07 | 1.07 |
| 3 | 67.2 | 6.53 | 0.54 | 14.17 | 1.05 | 0.6 | 4.54 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.736 | 0.58 | 1.84666 / 23.8 | element 1 |
| 2 | 12.105 | 2.19 | 1.497 / 81.5 | element 2 |
| 3 | -191.586 | 0.08 | air |  |
| 4 | 12.295 | 1.29 | 1.804 / 46.6 | element 3 |
| 5 | 36.371 | d5 | air |  |
| 6 | 12.597 | 0.27 | 1.883 / 40.8 | element 4 |
| 7 | 1.74 | 0.8 | air |  |
| 8 | -2.912 | 0.27 | 1.883 / 40.8 | element 5 |
| 9 | 9.701 | 0.08 | air |  |
| 10 | 5.817 | 0.96 | 1.92286 / 18.9 | element 6 |
| 11 | -14.057 | d11 | air |  |
| 12 | infinity | 0.24 | air | stop |
| 13 | 8.096 | 1.34 | 1.58313 / 59.4 | element 7, asphere |
| 14 | -6.559 | 0.09 | air | asphere |
| 15 | 13.132 | 1.16 | 1.54928 / 62.9 | element 8 |
| 16 | -3.757 | 0.27 | 1.84666 / 23.8 | element 9 |
| 17 | -7.235 | d17 | air |  |
| 18 | -5.626 | 0.77 | 1.66443 / 33.2 | element 10 |
| 19 | -3.006 | 0.38 | 1.58313 / 59.4 | element 11 |
| 20 | 9.042 | d20 | air | asphere |
| 21 | 14.947 | 0.53 | 1.48749 / 70.2 | element 12 |
| 22 | -12.933 | 0.08 | air |  |
| 23 | 3.898 | 0.33 | 1.84666 / 23.8 | element 13 |
| 24 | 2.3 | 0.2 | air |  |
| 25 | 3.42 | 0.62 | 1.6968 / 55.5 | element 14 |
| 26 | -53.262 | 1.1 | air |  |
| 27 | infinity | 1.04 | 1.51633 / 64.2 |  |
| 28 | infinity | 1.02 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -2.14345 | -4.28672E-04 | 2.11439E-04 | -3.05526E-05 | 2.86864E-06 |
| 14 | -2.01759 | -3.84325E-04 | 1.10427E-04 | -5.95803E-06 | 0 |
| 20 | -36.1568 | 3.11685E-03 | -1.27172E-03 | 1.54279E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 12.39 | mm | 0.0496 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 67.2 | mm | 0.269 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 66.6195). The
  patent means something else, or the number was misread.
