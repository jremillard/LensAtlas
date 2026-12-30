# Zoom lens, 17 elements, 93.38 to 138.92 mm, f/4.64 to 5.84

- lens: US10338357B2/example-1
- source: US10338357B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 93.38 to 138.92
- f_number: 4.64 to 5.84
- half_field_deg: 13.26 to 8.71
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable-power optical system, optical device, and
method for manufacturing variable-power optical system". It has 17 elements and one aspheric
surface. The focal length is 93.38 to 138.92 mm at f/4.64 to 5.84, with a half field of 13.26 to
8.71 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 18 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d21 | d25 | d28 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 93.38 | 4.64 | 13.26 | 3.166 | 34.072 | 28.995 | 38.517152 |
| 2 | 138.92 | 5.84 | 8.71 | 35.238 | 2 | 3.499 | 64.011041 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1 | 1.7725 / 49.62 | element 1 |
| 2 | 38.0487 | 4.926 | 1.84666 / 23.78 | element 2 |
| 3 | 92.6329 | 4.033 | air |  |
| 4 | -79.597 | 1 | 1.804 / 46.6 | element 3 |
| 5 | -1847.4278 | 1.571 | air |  |
| 6 | 439.1344 | 4.55 | 1.603 / 65.44 | element 4 |
| 7 | -79.0578 | 0.2 | air |  |
| 8 | 70.0266 | 4.476 | 1.59319 / 67.9 | element 5 |
| 9 | -1174.3767 | 0.924 | air |  |
| 10 | 30.2852 | 5.401 | 1.5168 / 63.88 | element 6 |
| 11 | 80.2486 | 7.041 | air |  |
| 12 | 89.7685 | 1 | 1.801 / 34.92 | element 7 |
| 13 | 26.2728 | 26.134 | air |  |
| 14 | 38.2542 | 3.107 | 1.71999 / 50.27 | element 8 |
| 15 | 74.6638 | 2.363 | air |  |
| 16 | -63.753 | 1 | 1.78472 / 25.64 | element 9 |
| 17 | -218.9616 | 1.761 | air |  |
| 18 | infinity | 1.494 | air | stop |
| 19 | 99.6511 | 4.239 | 1.743 / 49.25 | element 10, asphere |
| 20 | -52.5406 | 1 | 1.80518 / 25.45 | element 11 |
| 21 | -90.0254 | d21 | air |  |
| 22 | -65.1159 | 1 | 1.8061 / 40.97 | element 12 |
| 23 | 74.9909 | 1.59 | air |  |
| 24 | -145.6105 | 8.5 | 1.84666 / 23.78 | element 13 |
| 25 | -51.3339 | d25 | air |  |
| 26 | 91.8683 | 1 | 1.84666 / 23.78 | element 14 |
| 27 | 38.8688 | 8 | 1.734 / 51.51 | element 15 |
| 28 | -73.0564 | d28 | air |  |
| 29 | -51.7878 | 1 | 1.8061 / 40.97 | element 16 |
| 30 | 34.9316 | 6.503 | 1.84666 / 23.78 | element 17 |
| 31 | -2161.1855 | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 19 | 0 | -1.1991E-06 | 6.97302E-10 | -8.64409E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 93.38 | mm | 0.374 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.52 | mm | 0.154 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 138.92 | mm | 0.556 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 64.02 | mm | 0.256 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
