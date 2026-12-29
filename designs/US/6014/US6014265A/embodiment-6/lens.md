# Zoom lens, 7 elements, 30.5 to 87 mm, f/4.48 to 10.06

- lens: US6014265A/embodiment-6
- source: US6014265A
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 30.5 to 87
- f_number: 4.48 to 10.06
- half_field_deg: 28.8 to 11.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom optical system". It has 7 elements
and 2 aspheric surfaces. The focal length is 30.5 to 87 mm at f/4.48 to 10.06, with a half field of
28.8 to 11.1 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d5 | d10 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 30.5 | 4.48 | 28.8 | 1.132 | 2.268 | 12.496 | 5.997 |
| 2 | 50 | 6.43 | 18.5 | 8.191 | 1.728 | 5.976 | 20.397 |
| 3 | 87 | 10.06 | 11.1 | 14.285 | 0.61 | 1 | 47.182 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.733 | 4.007 | 1.4896 / 68.53 | element 1 |
| 2 | 42.487 | 1.5 | 1.84666 / 23.78 | element 2 |
| 3 | 32.035 | d3 | air |  |
| 4 | 38.65 | 2.345 | 1.84666 / 23.78 | element 3 |
| 5 | 97.253 | d5 | air |  |
| 6 | -16.046 | 2.729 | 1.84666 / 23.78 | element 4 |
| 7 | -54.905 | 0.2 | air |  |
| 8 | infinity | 3.153 | air | stop |
| 9 | 60.542 | 3.449 | 1.75581 / 44.04 | element 5 |
| 10 | -17.19 | d10 | air | asphere |
| 11 | -20.641 | 0.3 | 1.52288 / 52.5 | element 6, asphere |
| 12 | -25.593 | 1.5 | 1.72916 / 54.68 | element 7 |
| 13 | 70.216 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | 7.87194E-05 | -8.24497E-07 | 3.55424E-08 | -4.63116E-10 |
| 11 | 0.79521 | 8.41455E-05 | -1.43845E-07 | 4.10744E-09 | -2.90057E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 30.5 | mm | 0.122 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 87 | mm | 0.348 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
