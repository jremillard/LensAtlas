# Zoom lens, 7 elements, 4.50832 to 12.89769 mm, f/2.5349 to 4.5

- lens: US6538824B1/example-3
- source: US6538824B1
- example: Example 3, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.50832 to 12.89769
- f_number: 2.5349 to 4.5
- half_field_deg: 32 to 12.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Electronic image pickup equipment". It has
7 elements and 3 aspheric surfaces. The focal length is 4.50832 to 12.89769 mm at f/2.5349 to 4.5,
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
| 1 | 4.50832 | 2.5349 | 32 | 12.95262 | 1.68696 | 1.18583 | 1.2 |
| 2 | 7.73017 | 3.2431 | 20 | 5.65324 | 5.94052 | 1.19589 | 1.2 |
| 3 | 12.89769 | 4.5 | 12.3 | 2 | 13.18015 | 0.57807 | 1.2 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -14880 | 0.8 | 1.6935 / 53.21 | element 1 |
| 2 | 9.3799 | 0.3 | air | asphere |
| 3 | 10.2288 | 0.8 | 1.757 / 47.82 | element 2 |
| 4 | 5.3486 | 1.7182 | air |  |
| 5 | 7.2124 | 2.0519 | 1.84666 / 23.78 | element 3 |
| 6 | 12.3788 | d6 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 4.3412 | 3.0928 | 1.8061 / 40.92 | element 4, asphere |
| 9 | -175.9817 | 0.5 | 1.84666 / 23.78 | element 5 |
| 10 | 3.5171 | 0.7411 | air |  |
| 11 | 5.4392 | 1.5159 | 1.6935 / 53.21 | element 6 |
| 12 | 27.142 | d12 | air | asphere |
| 13 | 47.2987 | 1.7503 | 1.8061 / 40.92 | element 7 |
| 14 | -14.9152 | d14 | air |  |
| 15 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 16 | infinity | 1.5 | 1.54771 / 62.84 |  |
| 17 | infinity | 0.8 | air |  |
| 18 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -4.1467E-04 | -4.7647E-06 | -2.6213E-08 |
| 8 | 0 | -5.295E-04 | 1.0863E-07 | -3.1802E-06 |
| 12 | 0 | 1.5348E-03 | 8.2051E-05 | -7.2915E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.50832 | mm | 0.018 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 7.73017 | mm | 0.0309 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 12.89769 | mm | 0.0516 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
