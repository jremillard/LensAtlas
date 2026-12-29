# Zoom lens, 7 elements, 30.5 to 117 mm, f/3.9 to 11.71

- lens: US6014265A/embodiment-4
- source: US6014265A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 30.5 to 117
- f_number: 3.9 to 11.71
- half_field_deg: 29.8 to 8.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom optical system". It has 7 elements
and 2 aspheric surfaces. The focal length is 30.5 to 117 mm at f/3.9 to 11.71, with a half field of
29.8 to 8.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d9 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 30.5 | 3.9 | 29.8 | 1.147 | 3.321 | 10.057 | 6.998 |
| 2 | 60 | 7.04 | 15.8 | 10.942 | 1.706 | 4.613 | 30.414 |
| 3 | 117 | 11.71 | 8.4 | 26.87 | 0.2 | 2.047 | 67.35 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.833 | 4.166 | 1.84666 / 23.78 | element 1 |
| 2 | 24.289 | 0.1 | air |  |
| 3 | 22.307 | 3.58 | 1.48749 / 70.23 | element 2 |
| 4 | 56.12 | d4 | air |  |
| 5 | infinity | 1.691 | air | stop |
| 6 | -10.374 | 1.5 | 1.6393 / 44.87 | element 3 |
| 7 | -18.85 | 0.2 | air |  |
| 8 | 49.204 | 3.256 | 1.56384 / 60.67 | element 4 |
| 9 | -11.983 | d9 | air | asphere |
| 10 | -165.021 | 1.5 | 1.788 / 47.37 | element 5 |
| 11 | 25.722 | 1.769 | air |  |
| 12 | -379.466 | 4.269 | 1.60311 / 60.64 | element 6 |
| 13 | -12.261 | d13 | air |  |
| 14 | -11.302 | 1.5 | 1.48749 / 70.23 | element 7, asphere |
| 15 | 55.984 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 1.34221 | 2.7522E-04 | 6.11657E-07 | 6.53307E-08 | -6.04534E-10 |
| 14 | -0.09533 | 1.0496E-04 | 1.20141E-07 | 5.65953E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 30.5 | mm | 0.122 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 60 | mm | 0.24 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 117 | mm | 0.468 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
