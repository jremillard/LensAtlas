# Zoom lens, 6 elements, 39.1 to 145.5 mm, f/4.36 to 11

- lens: US6014265A/embodiment-8
- source: US6014265A
- example: Embodiment 8, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.1 to 145.5
- f_number: 4.36 to 11
- half_field_deg: 23.2 to 6.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom optical system". It has 6 elements
and 2 aspheric surfaces. The focal length is 39.1 to 145.5 mm at f/4.36 to 11, with a half field of
23.2 to 6.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d7 | d11 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 39.1 | 4.36 | 23.2 | 0.2 | 3.297 | 18.629 | 7 |
| 2 | 75 | 6.7 | 13 | 9.132 | 13.431 | 8.495 | 27.419 |
| 3 | 145.5 | 11 | 6.8 | 17.978 | 20.926 | 1 | 64.287 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -28.39 | 2.494 | 1.84666 / 23.78 | element 1 |
| 2 | -92.579 | 0.125 | air |  |
| 3 | 85.188 | 3.571 | 1.48749 / 70.23 | element 2 |
| 4 | -33.911 | d4 | air |  |
| 5 | 26.716 | 2.66 | 1.84666 / 23.78 | element 3 |
| 6 | 52.926 | 5.303 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -16.233 | 1.5 | 1.84666 / 23.78 | element 4 |
| 9 | -28.266 | 1.211 | air |  |
| 10 | 61.727 | 5 | 1.52542 / 55.78 | element 5 |
| 11 | -16.849 | d11 | air | asphere |
| 12 | -14.163 | 2 | 1.52542 / 55.78 | element 6, asphere |
| 13 | 81.186 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | 3.49942E-05 | 4.4998E-07 | 3.33849E-10 | -1.91736E-10 |
| 12 | -0.64236 | 2.55484E-05 | 7.33897E-07 | -1.36011E-08 | 5.71927E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.1 | mm | 0.156 | printed | lens table of Embodiment 8 in text.md |
| f_2 | focal length | position 2 | 75 | mm | 0.3 | printed | lens table of Embodiment 8 in text.md |
| f_3 | focal length | position 3 | 145.5 | mm | 0.582 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
