# Zoom lens, 11 elements, 6.39641 to 62.70339 mm, f/2.8054 to 3.6279

- lens: US6829101B2/example-5
- source: US6829101B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.39641 to 62.70339
- f_number: 2.8054 to 3.6279
- half_field_deg: 30.3 to 3.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens, and image pickup apparatus". It has
11 elements and 3 aspheric surfaces. The focal length is 6.39641 to 62.70339 mm at f/2.8054 to
3.6279, with a half field of 30.3 to 3.3 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d11 | d12 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.39641 | 2.8054 | 30.3 | 1 | 23.4021 | 5.09401 | 3.9566 | 4.90851 |
| 2 | 19.90019 | 3.4834 | 10.3 | 13.0407 | 11.36142 | 0.98072 | 5.2741 | 7.7043 |
| 3 | 62.70339 | 3.6279 | 3.3 | 22.20214 | 2.2 | 0.8 | 10.93142 | 2.22767 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.6556 | 1.8 | 1.84666 / 23.78 | element 1 |
| 2 | 30.0106 | 0.16 | air |  |
| 3 | 30.8829 | 6.15 | 1.497 / 81.54 | element 2 |
| 4 | -626.859 | 0.15 | air |  |
| 5 | 26.1624 | 4.25 | 1.618 / 63.33 | element 3 |
| 6 | 97.7276 | d6 | air |  |
| 7 | 102.2113 | 1.1 | 1.883 / 40.76 | element 4 |
| 8 | 8.211 | 4.2 | air |  |
| 9 | -24.5554 | 0.85 | 1.51742 / 52.43 | element 5 |
| 10 | 9.9994 | 3.55 | 1.84666 / 23.78 | element 6 |
| 11 | 53.5317 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 7.8453 | 3.5 | 1.58913 / 61.15 | element 7, asphere |
| 14 | -10.8879 | 0.8 | 1.72916 / 54.68 | element 8 |
| 15 | -26.0761 | 0.2 | air |  |
| 16 | 9.9883 | 2.2 | 1.497 / 81.54 | element 9 |
| 17 | 54.8075 | 0.8 | 1.71736 / 29.52 | element 10 |
| 18 | 5.0104 | d18 | air |  |
| 19 | 13.8018 | 2.9 | 1.58913 / 61.15 | element 11, asphere |
| 20 | -33.2179 | d20 | air | asphere |
| 21 | infinity | 1.2 | 1.51633 / 64.14 |  |
| 22 | infinity | 1.1 | 1.54771 / 62.84 |  |
| 23 | infinity | 0.8 | air |  |
| 24 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 25 | infinity | 1.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -0.97 | 3.5298E-05 | 1.0823E-07 | 1.1598E-09 | 0 |
| 19 | 0.451 | -2.5179E-04 | -1.854E-05 | 1.2085E-06 | -4.1443E-08 |
| 20 | 29.8002 | -2.5326E-04 | -1.5387E-05 | 9.5607E-07 | -2.7511E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.39641 | mm | 0.0256 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 19.90019 | mm | 0.0796 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 62.70339 | mm | 0.251 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
