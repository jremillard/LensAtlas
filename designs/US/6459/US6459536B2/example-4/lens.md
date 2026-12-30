# Zoom lens, 7 elements, 36.17 to 103.49 mm, f/3.97 to 11.35

- lens: US6459536B2/example-4
- source: US6459536B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.17 to 103.49
- f_number: 3.97 to 11.35
- half_field_deg: 30.135 to 11.76
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system, and image pickup system
using the same". It has 7 elements and 2 aspheric surfaces. The focal length is 36.17 to 103.49 mm
at f/3.97 to 11.35, with a half field of 30.135 to 11.76 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d14 |
|---|---|---|---|---|---|
| 1 | 36.17 | 3.97 | 30.135 | 15.5 | 4.390967 |
| 2 | 67.35 | 7.39 | 17.615 | 6.84 | 30.914277 |
| 3 | 103.49 | 11.35 | 11.76 | 3.33 | 61.66999 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -31.53 | 1.1 | 1.6668 / 33.05 | element 1 |
| 2 | -77.84 | 1.1 | air |  |
| 3 | 106.56 | 2.05 | 1.5254 / 55.81 | element 2, asphere |
| 4 | 122.04 | 5 | air |  |
| 5 | 33.95 | 0.92 | 1.834 / 37.16 | element 3 |
| 6 | 17.48 | 3.77 | 1.5182 / 58.9 | element 4 |
| 7 | -14.24 | 1 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | -29.68 | 2.35 | 1.5254 / 55.81 | element 5, asphere |
| 10 | -27.39 | 5.04 | air |  |
| 11 | -26.39 | 1.31 | 1.5163 / 64.14 | element 6 |
| 12 | -37.75 | 3.75 | air |  |
| 13 | -14.5 | 1.62 | 1.7292 / 54.68 | element 7 |
| 14 | -54.38 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 7.5594 | -9.1595E-05 | -9.1569E-07 | 1.7094E-08 | -2.5636E-10 | 0 |
| 9 | 8.3392 | 6.5726E-05 | 1.7278E-07 | -2.4038E-10 | 1.1693E-10 | -4.6672E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.17 | mm | 0.145 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 67.35 | mm | 0.269 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 103.49 | mm | 0.414 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 4.39 | mm | 0.05 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 30.93 | mm | 0.124 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 61.68 | mm | 0.247 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Example 8 of the patent is the same lens with a longer long end: f = 126.19 mm with d8 = 2.15 mm.
