# Zoom lens, 6 elements, 39.3 to 114.999 mm, f/4.76 to 11.14

- lens: US6480342B1/embodiment-9
- source: US6480342B1
- example: Embodiment 9, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.3 to 114.999
- f_number: 4.76 to 11.14
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 6 elements and 3
aspheric surfaces. The focal length is 39.3 to 114.999 mm at f/4.76 to 11.14. The table gives 3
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
| 1 | 39.3 | 4.76 | not given | 12.47 | 9.12 |
| 2 | 69.852 | 7.6 | not given | 5.34 | 35.15 |
| 3 | 114.999 | 11.14 | not given | 1.75 | 73.63 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 229.354 | 1.45 | 1.6935 / 53.2 | element 1 |
| 2 | 64.252 | 3.65 | air | asphere |
| 3 | 98.735 | 1.7 | 1.6727 / 32.1 | element 2 |
| 4 | 19.938 | 7.98 | 1.56384 / 60.7 | element 3 |
| 5 | -13.933 | 1 | air |  |
| 6 | infinity | d6 | air | stop |
| 7 | -61.59 | 1.6 | 1.58313 / 59.38 | element 4 |
| 8 | 82.135 | 0.96 | air | asphere |
| 9 | 50.096 | 3.72 | 1.54814 / 45.79 | element 5 |
| 10 | -34.881 | 4.52 | air |  |
| 11 | -9.903 | 1.55 | 1.713 / 53.87 | element 6, asphere |
| 12 | -42.54 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 8.736 | 8.26111E-05 | 4.49796E-07 | 5.40741E-09 | 2.28243E-11 |
| 8 | -12.047 | -6.31438E-05 | -4.92012E-07 | 5.21615E-09 | -1.44081E-10 |
| 11 | 0 | 1.33628E-05 | -5.57217E-08 | 5.34173E-09 | -2.55185E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.3 | mm | 0.157 | printed | lens table of Embodiment 9 in text.md |
| f_2 | focal length | position 2 | 69.852 | mm | 0.279 | printed | lens table of Embodiment 9 in text.md |
| f_3 | focal length | position 3 | 114.999 | mm | 0.46 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
