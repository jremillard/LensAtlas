# Zoom lens, 7 elements, 4.51447 to 12.88959 mm, f/2.5874 to 4.5

- lens: US6538824B1/example-5
- source: US6538824B1
- example: Example 5, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.51447 to 12.88959
- f_number: 2.5874 to 4.5
- half_field_deg: 32 to 12.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Electronic image pickup equipment". It has
7 elements and 3 aspheric surfaces. The focal length is 4.51447 to 12.88959 mm at f/2.5874 to 4.5,
with a half field of 32 to 12.3 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d12 | d14 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 4.51447 | 2.5874 | 32 | 12.81499 | 2.02134 | 0.66769 | 1.209 |
| 2 | 8.62182 | 3.5287 | 18.1 | 4.92338 | 7.44412 | 0.59868 | 1.209 |
| 3 | 12.88959 | 4.5 | 12.3 | 2 | 12.92512 | 0.58837 | 1.209 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 215200 | 1.4495 | 1.6935 / 53.21 | element 1 |
| 2 | -255800 | 0.2 | air | asphere |
| 3 | 60.0973 | 0.8 | 1.757 / 47.82 | element 2 |
| 4 | 5.0935 | 1.5384 | air |  |
| 5 | 6.3074 | 2.2638 | 1.84666 / 23.78 | element 3 |
| 6 | 9.3748 | d6 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 4.1304 | 2.5732 | 1.8061 / 40.92 | element 4, asphere |
| 9 | -11.7751 | 0.5 | 1.76182 / 26.52 | element 5 |
| 10 | 3.1492 | 0.7939 | air |  |
| 11 | 4.8685 | 1.466 | 1.6935 / 53.21 | element 6 |
| 12 | 13.7926 | d12 | air | asphere |
| 13 | 24.842 | 1.8696 | 1.7859 / 44.2 | element 7 |
| 14 | -16.7264 | d14 | air |  |
| 15 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 16 | infinity | 1.5 | 1.54771 / 62.84 |  |
| 17 | infinity | 0.8 | air |  |
| 18 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -2.4509E-04 | 1.3879E-06 | 9.0581E-10 |
| 8 | 0 | -5.0677E-04 | -3.2077E-05 | -8.7757E-07 |
| 12 | 0 | 1.7107E-03 | 1.1805E-07 | 8.2007E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.51447 | mm | 0.0181 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 8.62182 | mm | 0.0345 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 12.88959 | mm | 0.0516 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: r3 is printed as 0.0973, a digit is missing. With 60.0973 the three printed
  focal lengths and the image distance follow.
- Misprint corrected: A8 of surface 2 is printed as 9.0581e-7. With 9.0581e-10 the picture at 4.5 mm
  is sharp to the edge (5 instead of 300 micrometers). Example 6, which is nearly the same, has
  9.4346e-10 there.
