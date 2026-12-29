# Zoom lens, 7 elements, 7.73 to 19.64 mm, f/2.02 to 2.81

- lens: US5260834A/example-2
- source: US5260834A
- example: Example 2, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.73 to 19.64
- f_number: 2.02 to 2.81
- half_field_deg: 22.2 to 8.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Small zoom lens system". It has 7 elements
and 2 aspheric surfaces. The focal length is 7.73 to 19.64 mm at f/2.02 to 2.81, with a half field
of 22.2 to 8.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d9 | d15 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.73 | 2.02 | 22.2 | 0.763 | 7.173 | 4.36 | 4.294 | 0.999749 |
| 2 | 12.32 | 2.28 | 14.3 | 4.687 | 3.249 | 2.987 | 5.667 | 0.999792 |
| 3 | 19.64 | 2.81 | 8.8 | 7.136 | 0.801 | 0.797 | 7.856 | 0.999842 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.3135 | 0.8487 | 1.84666 / 23.78 | element 1 |
| 2 | 9.4848 | 1.1664 | air |  |
| 3 | 42.3271 | 2.3077 | 1.6968 / 56.49 | element 2 |
| 4 | -19.4338 | d4 | air |  |
| 5 | -11.5165 | 0.6988 | 1.6968 / 56.49 | element 3 |
| 6 | 8.0295 | 0.0317 | air |  |
| 7 | 6.968 | 1.4673 | 1.84666 / 23.78 | element 4 |
| 8 | 12.2532 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 5.5206 | 3.216 | 1.6935 / 53.23 | element 5, asphere |
| 11 | -17.8955 | 0.1117 | air |  |
| 12 | 14.1507 | 0.6999 | 1.84666 / 23.78 | element 6 |
| 13 | 4.3953 | 0.5538 | air |  |
| 14 | 9.8984 | 1.6768 | 1.6935 / 53.23 | element 7, asphere |
| 15 | 241.3552 | d15 | air |  |
| 16 | infinity | 1.2 | 1.51633 / 64.15 |  |
| 17 | infinity | 3.3 | 1.54771 / 62.83 |  |
| 18 | infinity | 0.375 | air |  |
| 19 | infinity | 0.45 | 1.51633 / 64.15 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | -8.0069E-04 | -1.264E-05 | -1.0605E-06 | 5.2813E-09 |
| 14 | 0 | -5.9282E-05 | -4.0714E-05 | 3.4334E-06 | 4.7012E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.73 | mm | 0.0309 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 12.32 | mm | 0.0493 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 19.64 | mm | 0.0786 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
