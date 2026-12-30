# Zoom lens, 9 elements, 28.84 to 78 mm, f/4.6 to 8

- lens: US5483380A/example-1
- source: US5483380A
- example: Example 1, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.84 to 78
- f_number: 4.6 to 8
- half_field_deg: 37.77 to 15.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact zoom lens system having high zoom
ratio and wide view angle". It has 9 elements and one aspheric surface. The focal length is 28.84 to
78 mm at f/4.6 to 8, with a half field of 37.77 to 15.65 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d8 | d12 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 28.84 | 4.6 | 37.765 | 3.269 | 0.341 | 13.14 | 4.20794 |
| 2 | 48 | 6 | 24.632 | 2.397 | 1.213 | 6.88 | 21.478999 |
| 3 | 78 | 8 | 15.646 | 3.09 | 0.52 | 2.507 | 51.046727 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -29.935 | 1.3 | 1.65844 / 50.86 | element 1 |
| 2 | 276.982 | d2 | air |  |
| 3 | 29.323 | 2.447 | 1.60342 / 38.01 | element 2 |
| 4 | -875.557 | 1.912 | air |  |
| 5 | -17.829 | 2.088 | 1.834 / 37.16 | element 3 |
| 6 | -61.216 | 0.179 | air |  |
| 7 | 125.064 | 3.688 | 1.51633 / 64.15 | element 4 |
| 8 | -20.368 | d8 | air | asphere |
| 9 | 27.111 | 5.774 | 1.53996 / 59.57 | element 5 |
| 10 | -10.124 | 1.2 | 1.8061 / 40.95 | element 6 |
| 11 | -18.618 | 0.8 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | -39.357 | 3.517 | 1.59551 / 39.21 | element 7 |
| 14 | -14.726 | 1.092 | air |  |
| 15 | -16.637 | 1.193 | 1.744 / 44.73 | element 8 |
| 16 | -43.461 | 4.546 | air |  |
| 17 | -12.395 | 1.8 | 1.6968 / 55.52 | element 9 |
| 18 | -62.066 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | 1.0209E-05 | -5.9663E-09 | -2.1208E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.84 | mm | 0.115 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 4.21 | mm | 0.0168 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 48 | mm | 0.192 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 78 | mm | 0.312 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
