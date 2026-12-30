# Zoom lens, 12 elements, 29.1 to 68.17 mm, f/3.6 to 4.63

- lens: US5267084A/example-5
- source: US5267084A
- example: Example 5, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.1 to 68.17
- f_number: 3.6 to 4.63
- half_field_deg: 38.46 to 16.93
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact, fast zoom lens system". It has 12
elements and one aspheric surface. The focal length is 29.1 to 68.17 mm at f/3.6 to 4.63, with a
half field of 38.46 to 16.93 degrees. The table gives 3 positions.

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
| 1 | 29.1 | 3.6 | 38.46 | 3 | 14.506 | 6.446822 |
| 2 | 44.31 | 4.1 | 25.4 | 14.198 | 7.206 | 20.967249 |
| 3 | 68.17 | 4.63 | 16.93 | 26.49 | 1.614 | 39.340034 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -800 | 2.3 | 1.834 / 37.16 | element 1 |
| 2 | 36.57 | 2.099 | air |  |
| 3 | 39.897 | 5.51 | 1.51633 / 64.15 | element 2 |
| 4 | -597.969 | 0.2 | air |  |
| 5 | 49.018 | 5.558 | 1.6223 / 53.2 | element 3 |
| 6 | -117.434 | d6 | air |  |
| 7 | -52.214 | 1.3 | 1.72916 / 54.68 | element 4 |
| 8 | 16.799 | 3.26 | air |  |
| 9 | 23.685 | 3.647 | 1.78472 / 25.68 | element 5 |
| 10 | -43.345 | 1.825 | air |  |
| 11 | infinity | 5.801 | air | stop |
| 12 | -19.169 | 1.308 | 1.78472 / 25.68 | element 6 |
| 13 | 20.527 | 5.278 | 1.58913 / 61.18 | element 7 |
| 14 | -24.131 | 0.2 | air | asphere |
| 15 | 105.845 | 5.156 | 1.51633 / 64.15 | element 8 |
| 16 | -21.946 | 0.199 | air |  |
| 17 | -76.006 | 3.707 | 1.51633 / 64.15 | element 9 |
| 18 | -23.836 | d18 | air |  |
| 19 | -44.045 | 3.5 | 1.80518 / 25.43 | element 10 |
| 20 | -25.625 | 0.2 | air |  |
| 21 | -60.581 | 1.88 | 1.7725 / 49.66 | element 11 |
| 22 | -2605.015 | 6.46 | air |  |
| 23 | -18.782 | 2.1 | 1.72916 / 54.68 | element 12 |
| 24 | -112.63 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 0 | 2.2286E-05 | 9.7844E-08 | 2.9158E-10 | 4.8489E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.1 | mm | 0.116 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 6.45 | mm | 0.0258 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 44.31 | mm | 0.177 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 20.97 | mm | 0.0839 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 68.17 | mm | 0.273 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 39.35 | mm | 0.157 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Look again: with the numbers of this file the picture is not sharp, also on the axis. A number in
  the patent is probably misprinted. No single change is proven, so nothing was changed.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
