# Zoom lens, 12 elements, 36 to 68.2 mm, f/2.88 to 3.6

- lens: US5267084A/example-1
- source: US5267084A
- example: Example 1, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 68.2
- f_number: 2.88 to 3.6
- half_field_deg: 32.08 to 17.18
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact, fast zoom lens system". It has 12
elements and one aspheric surface. The focal length is 36 to 68.2 mm at f/2.88 to 3.6, with a half
field of 32.08 to 17.18 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d18 | d24 |
|---|---|---|---|---|---|---|
| 1 | 36 | 2.88 | 32.08 | 4.6 | 11.341 | 7.077015 |
| 2 | 49.5 | 3.22 | 23.35 | 14.803 | 6.164 | 16.094597 |
| 3 | 68.2 | 3.6 | 17.18 | 23.671 | 1.614 | 27.53537 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -800 | 2.4 | 1.68893 / 31.08 | element 1 |
| 2 | 61.241 | 0.255 | air |  |
| 3 | 66.83 | 4.6 | 1.60311 / 60.7 | element 2 |
| 4 | 1601.373 | 0.2 | air |  |
| 5 | 47.535 | 4.5 | 1.6583 / 57.33 | element 3 |
| 6 | 2166.091 | d6 | air |  |
| 7 | -53.803 | 1.3 | 1.7725 / 49.66 | element 4 |
| 8 | 18.861 | 0.75 | air |  |
| 9 | 22.986 | 4.916 | 1.80518 / 25.43 | element 5 |
| 10 | -773.166 | 1.5 | air |  |
| 11 | infinity | 4.552 | air | stop |
| 12 | 55.93 | 5 | 1.58913 / 61.18 | element 6 |
| 13 | -29.993 | 1.6 | air | asphere |
| 14 | -20.326 | 2.312 | 1.78472 / 25.68 | element 7 |
| 15 | 64.526 | 5.494 | 1.6968 / 55.52 | element 8 |
| 16 | -20.043 | 0.2 | air |  |
| 17 | -156.451 | 3.011 | 1.60311 / 60.7 | element 9 |
| 18 | -32.017 | d18 | air |  |
| 19 | -55.646 | 3.5 | 1.80518 / 25.43 | element 10 |
| 20 | -26.78 | 2.463 | air |  |
| 21 | -28.784 | 1.8 | 1.6968 / 55.52 | element 11 |
| 22 | -660.853 | 4.96 | air |  |
| 23 | -22.14 | 2.1 | 1.72916 / 54.68 | element 12 |
| 24 | -112.63 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0 | 2.7011E-05 | 5.3504E-09 | 1.0223E-09 | -3.5508E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.08 | mm | 0.0283 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 49.5 | mm | 0.198 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 16.1 | mm | 0.0644 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 68.2 | mm | 0.273 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 27.54 | mm | 0.11 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
