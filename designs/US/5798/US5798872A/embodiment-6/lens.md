# Zoom lens, 8 elements, 4.8 to 14.4 mm, f/2.8 to 4.64

- lens: US5798872A/embodiment-6
- source: US5798872A
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.8 to 14.4
- f_number: 2.8 to 4.64
- half_field_deg: 35 to 12.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 8 elements and 2
aspheric surfaces. The focal length is 4.8 to 14.4 mm at f/2.8 to 4.64, with a half field of 35 to
12.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d7 | d10 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 4.8 | 2.8 | 35 | 1.76145 | 11.79949 | 8.01872 | 1.10574 |
| 2 | 8.31 | 3.18 | 20.7 | 9.00185 | 4.55909 | 5.89329 | 3.23118 |
| 3 | 14.4 | 4.64 | 12.3 | 11.55882 | 2.00212 | 1.42966 | 7.6948 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.273 | 4 | 1.34139 / 93.79 | element 1 |
| 2 | -133.2543 | d2 | air |  |
| 3 | 47.88 | 1 | 1.7725 / 49.6 | element 2 |
| 4 | 5.8314 | 3.6769 | air |  |
| 5 | -39.1283 | 1 | 1.48749 / 70.21 | element 3 |
| 6 | 16.9614 | 2.4 | 1.80518 / 25.43 | element 4 |
| 7 | -396.4755 | d7 | air | asphere |
| 8 | infinity | 1 | air | stop |
| 9 | -21.8233 | 1 | 1.58423 / 30.49 | element 5 |
| 10 | -35.4237 | d10 | air |  |
| 11 | 7.4903 | 4.1749 | 1.6779 / 55.33 | element 6, asphere |
| 12 | -37.9091 | 0.266 | air |  |
| 13 | 21.8535 | 1 | 1.84666 / 23.78 | element 7 |
| 14 | 6.5502 | 0.8174 | air |  |
| 15 | 18.8072 | 2.2 | 1.7725 / 49.6 | element 8 |
| 16 | -23.5069 | d16 | air |  |
| 17 | infinity | 4 | 1.51633 / 64.15 |  |
| 18 | infinity | 1 | air |  |
| 19 | infinity | 2.1 | 1.51633 / 64.15 |  |
| 20 | infinity | 4.22 | 1.617 / 62.8 |  |
| 21 | infinity | 1 | air |  |
| 22 | infinity | 0.8 | 1.51633 / 64.15 |  |
| 23 | infinity | 1.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | 0 | -1.776E-04 | -3.08E-06 | 1.6998E-09 |
| 11 | 0 | -3.5982E-04 | -2.9379E-07 | -8.1428E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.8 | mm | 0.051 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 8.31 | mm | 0.0332 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 14.4 | mm | 0.0576 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
