# Zoom lens, 9 elements, 28.84 to 82.5 mm, f/4.6 to 8

- lens: US5483380A/example-2
- source: US5483380A
- example: Example 2, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.84 to 82.5
- f_number: 4.6 to 8
- half_field_deg: 37.77 to 14.81
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact zoom lens system having high zoom
ratio and wide view angle". It has 9 elements and one aspheric surface. The focal length is 28.84 to
82.5 mm at f/4.6 to 8, with a half field of 37.77 to 14.81 degrees. The table gives 3 positions.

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
| 1 | 28.84 | 4.6 | 37.765 | 3.232 | 0.615 | 13.38 | 4.132577 |
| 2 | 49.98 | 6 | 23.737 | 2.506 | 1.341 | 6.687 | 23.258436 |
| 3 | 82.5 | 8 | 14.811 | 3.094 | 0.753 | 2.45 | 54.901076 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -32.658 | 1.3 | 1.65844 / 50.86 | element 1 |
| 2 | 119.635 | d2 | air |  |
| 3 | 28.959 | 2.802 | 1.60342 / 38.01 | element 2 |
| 4 | -193.846 | 1.958 | air |  |
| 5 | -17.02 | 2.115 | 1.834 / 37.16 | element 3 |
| 6 | -63.355 | 0.22 | air |  |
| 7 | 159.253 | 3.75 | 1.51633 / 64.15 | element 4 |
| 8 | -19.431 | d8 | air | asphere |
| 9 | 26.696 | 5.89 | 1.53996 / 59.57 | element 5 |
| 10 | -10.193 | 1.2 | 1.8061 / 40.95 | element 6 |
| 11 | -18.823 | 0.8 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | -41.68 | 3.583 | 1.59551 / 39.21 | element 7 |
| 14 | -14.813 | 1.127 | air |  |
| 15 | -16.38 | 1.2 | 1.744 / 44.73 | element 8 |
| 16 | -44.98 | 4.517 | air |  |
| 17 | -12.606 | 1.8 | 1.6968 / 55.52 | element 9 |
| 18 | -65.414 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | 7.5716E-06 | 1.7822E-08 | -2.2029E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.84 | mm | 0.115 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 4.13 | mm | 0.0165 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 49.98 | mm | 0.2 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 23.26 | mm | 0.093 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 82.5 | mm | 0.33 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 54.91 | mm | 0.22 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
