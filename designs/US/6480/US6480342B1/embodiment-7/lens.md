# Zoom lens, 6 elements, 39.299 to 110.99 mm, f/4.76 to 10.99

- lens: US6480342B1/embodiment-7
- source: US6480342B1
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.299 to 110.99
- f_number: 4.76 to 10.99
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 6 elements and 2
aspheric surfaces. The focal length is 39.299 to 110.99 mm at f/4.76 to 10.99. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d12 |
|---|---|---|---|---|---|
| 1 | 39.299 | 4.76 | not given | 13.84 | 9.2 |
| 2 | 69.528 | 7.6 | not given | 5.4 | 36.17 |
| 3 | 110.99 | 10.99 | not given | 1.31 | 73.17 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 104.803 | 1.45 | 1.6935 / 53.2 | element 1 |
| 2 | 34.457 | 3.97 | air | asphere |
| 3 | 45.826 | 1.7 | 1.69895 / 30.13 | element 2 |
| 4 | 19.401 | 8.44 | 1.51633 / 64.14 | element 3 |
| 5 | -13.516 | 1 | air |  |
| 6 | infinity | d6 | air | stop |
| 7 | -117.332 | 1.74 | 1.63246 / 63.78 | element 4 |
| 8 | 55.62 | 1.25 | air | asphere |
| 9 | 29.778 | 3.6 | 1.53172 / 48.84 | element 5 |
| 10 | -36.624 | 4.39 | air |  |
| 11 | -11.525 | 1.58 | 1.72916 / 54.68 | element 6 |
| 12 | -131.72 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 8.738 | 5.85022E-05 | 3.29986E-07 | 1.34418E-08 | -3.1995E-10 | 4.33013E-12 |
| 8 | -12.046 | -3.71916E-05 | -9.91111E-08 | -8.1092E-09 | 9.65865E-11 | -7.35132E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.299 | mm | 0.157 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 69.528 | mm | 0.278 | printed | lens table of Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 110.99 | mm | 0.444 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
