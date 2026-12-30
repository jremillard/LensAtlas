# Zoom lens, 14 elements, 1 to 99.72 mm, f/2.02 to 8

- lens: US8248704B2/embodiment-5
- source: US8248704B2
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 99.72
- f_number: 2.02 to 8
- half_field_deg: 3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 14 elements and 3 aspheric surfaces. The focal length is 1 to 99.72 mm
at f/2.02 to 8, with a half field of 3 degrees. The table gives 3 positions.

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
- Field: not given in the lens table for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d17 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.02 | 3 | 0.55 | 17.88 | 1.54 | 6.04 |
| 2 | 14.18 | 2.76 | not given | 13.84 | 4.59 | 5.71 | 1.87 |
| 3 | 99.72 | 8 | not given | 17.17 | 1.27 | 0.6 | 6.98 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.17 | 0.58 | 1.84666 / 23.8 | element 1 |
| 2 | 12.607 | 2.2 | 1.497 / 81.5 | element 2 |
| 3 | -224.136 | 0.08 | air |  |
| 4 | 12.719 | 1.57 | 1.834 / 37.2 | element 3 |
| 5 | 36.393 | d5 | air |  |
| 6 | 11.033 | 0.27 | 1.883 / 40.8 | element 4 |
| 7 | 1.644 | 0.8 | air |  |
| 8 | -4.381 | 0.27 | 1.883 / 40.8 | element 5 |
| 9 | 5.849 | 0.08 | air |  |
| 10 | 4.048 | 1.03 | 1.94595 / 18 | element 6 |
| 11 | -236.991 | d11 | air |  |
| 12 | infinity | 0.24 | air | stop |
| 13 | 8.048 | 1.5 | 1.58313 / 59.4 | element 7, asphere |
| 14 | -7.802 | 0.09 | air | asphere |
| 15 | 470.053 | 1.29 | 1.56384 / 60.7 | element 8 |
| 16 | -4.008 | 0.27 | 1.92286 / 18.9 | element 9 |
| 17 | -5.918 | d17 | air |  |
| 18 | -4.475 | 0.9 | 1.6668 / 33 | element 10 |
| 19 | -2.202 | 0.38 | 1.58313 / 59.4 | element 11 |
| 20 | 6.847 | d20 | air | asphere |
| 21 | 14.338 | 0.55 | 1.48749 / 70.2 | element 12 |
| 22 | -15.593 | 0.08 | air |  |
| 23 | 4.789 | 0.33 | 1.84666 / 23.8 | element 13 |
| 24 | 2.548 | 0.2 | air |  |
| 25 | 3.409 | 0.75 | 1.6968 / 55.5 | element 14 |
| 26 | -8.949 | 1.1 | air |  |
| 27 | infinity | 1.04 | 1.51633 / 64.2 |  |
| 28 | infinity | 1.02 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0.75343 | -1.36674E-03 | 1.47635E-04 | -5.59185E-06 | 7.29269E-08 |
| 14 | -0.966373 | 3.6537E-04 | 1.52783E-04 | -5.96449E-06 | 0 |
| 20 | -46.602 | 1.4005E-02 | -5.36914E-03 | 9.61917E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 14.18 | mm | 0.0567 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 99.72 | mm | 0.399 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 98.5651). The
  patent means something else, or the number was misread.
