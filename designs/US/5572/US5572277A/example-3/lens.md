# Zoom lens, 10 elements, 3 to 36 mm, f/1.81 to 2.79

- lens: US5572277A/example-3
- source: US5572277A
- example: Example 3, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3 to 36
- f_number: 1.81 to 2.79
- half_field_deg: 38.2 to 3.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 10 elements and 2
aspheric surfaces. The focal length is 3 to 36 mm at f/1.81 to 2.79, with a half field of 38.2 to
3.8 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d11 | d16 | d18 | d23 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 3 | 1.81 | 38.2 | 0.6 | 10.303 | 7.833 | 0.8 | 1.729 | 1.269943 |
| 2 | 9.63 | 2.76 | 13.8 | 7.816 | 4.21 | 1.733 | 1.591 | 7.039 | 1.269322 |
| 3 | 36 | 2.79 | 3.8 | 25.382 | 1.8 | 1.5 | 3.055 | 5.807 | 1.270228 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.5685 | 1.0005 | 1.80518 / 25.43 | element 1 |
| 2 | 21.0977 | 4.1763 | 1.6968 / 55.52 | element 2 |
| 3 | 568.2017 | 0.15 | air |  |
| 4 | 33.1352 | 1.6023 | 1.6968 / 55.52 | element 3 |
| 5 | 57.4032 | d5 | air |  |
| 6 | 40.9868 | 0.7 | 1.72916 / 54.68 | element 4 |
| 7 | 4.7744 | 3.5737 | air |  |
| 8 | -12.1975 | 0.7 | 1.48749 / 70.2 | element 5 |
| 9 | 7.2811 | 1.7049 | 1.84666 / 23.78 | element 6 |
| 10 | 16.9962 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 7.3259 | 2.4197 | 1.6779 / 55.33 | element 7, asphere |
| 13 | 22.9132 | 0.15 | air |  |
| 14 | 11.3567 | 0.75 | 1.84666 / 23.78 | element 8 |
| 15 | 5.4643 | 4.4044 | 1.48749 / 70.2 | element 9 |
| 16 | -13.099 | d16 | air |  |
| 17 | 7.7285 | 1 | 1.51633 / 64.15 | element 10, asphere |
| 18 | 10.0613 | d18 | air |  |
| 19 | infinity | 1.6 | 1.5242 / 70.2 |  |
| 20 | infinity | 2.9 | 1.54771 / 62.83 |  |
| 21 | infinity | 1.2 | air |  |
| 22 | infinity | 0.75 | 1.48749 / 70.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 12 | 0 | -2.2878E-04 | -3.2297E-06 |
| 17 | 0 | -5.3914E-04 | -1.8169E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.27 | mm | 0.006 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 9.63 | mm | 0.0385 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.27 | mm | 0.006 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 36 | mm | 0.144 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.27 | mm | 0.018 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
