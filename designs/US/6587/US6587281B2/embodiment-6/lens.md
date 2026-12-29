# Zoom lens, 11 elements, 5.931 to 60.987 mm, f/2.8 to 3.84

- lens: US6587281B2/embodiment-6
- source: US6587281B2
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.931 to 60.987
- f_number: 2.8 to 3.84
- half_field_deg: 30.2 to 3.04
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom image pickup optical system". It has
11 elements and 4 aspheric surfaces. The focal length is 5.931 to 60.987 mm at f/2.8 to 3.84, with a
half field of 30.2 to 3.04 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d11 | d16 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.931 | 2.8 | 30.2 | 0.96 | 23.14 | 5.11 | 3.71 | 7.72 |
| 2 | 17.234 | 3.18 | not given | 12.95 | 10.29 | 3.09 | 4.52 | 9.58 |
| 3 | 60.987 | 3.84 | 3.04 | 22.13 | 2.16 | 0.85 | 12.67 | 3.07 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.766 | 1.15 | 1.84666 / 23.78 | element 1 |
| 2 | 24.377 | 5.76 | 1.6968 / 55.53 | element 2 |
| 3 | 140.541 | 0.1 | air |  |
| 4 | 28.504 | 3.36 | 1.741 / 52.64 | element 3 |
| 5 | 81.346 | d5 | air |  |
| 6 | 54.614 | 1.15 | 1.816 / 46.62 | element 4 |
| 7 | 8.27 | 4.64 | air |  |
| 8 | -35.87 | 0.77 | 1.72 / 46.04 | element 5 |
| 9 | 10.497 | 2.88 | 1.84666 / 23.78 | element 6 |
| 10 | 117.037 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 12.956 | 1.73 | 1.6935 / 53.2 | element 7, asphere |
| 13 | 1112.783 | 0.1 | air | asphere |
| 14 | 8.935 | 1.71 | 1.816 / 46.62 | element 8 |
| 15 | 19.928 | 0.77 | 1.84666 / 23.78 | element 9 |
| 16 | 7.568 | d16 | air |  |
| 17 | -16.047 | 0.84 | 1.80518 / 25.42 | element 10 |
| 18 | 291.528 | 0.1 | air |  |
| 19 | 14.993 | 2.49 | 1.6935 / 53.2 | element 11, asphere |
| 20 | -14.169 | d20 | air | asphere |
| 21 | infinity | 3.5 | 1.51633 / 64.14 |  |
| 22 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0.272 | 1.64696E-04 | 5.95729E-06 | 0 |
| 13 | 4.704 | 2.52026E-04 | 5.36009E-06 | 7.74646E-08 |
| 19 | -0.077 | -1.84173E-04 | -2.87066E-06 | -1.53198E-07 |
| 20 | 2.056 | 2.0438E-04 | 9.6648E-08 | -2.09575E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.931 | mm | 0.0237 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 17.234 | mm | 0.0689 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 60.987 | mm | 0.244 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
