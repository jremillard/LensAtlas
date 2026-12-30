# Camera lens, 10 elements, 36 mm, f/1.45

- lens: US7663816B2/example-1
- source: US7663816B2
- example: Example 1, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36
- f_number: 1.45
- half_field_deg: 31.53
- wavelength_um: 0.5876
- reading: program
- magnification: 0 to -0.19633

## Description

A camera lens by Nikon Corporation from the patent "Wide-angle lens and imaging apparatus". It has
10 elements and one aspheric surface. The focal length is 36 mm at f/1.45, with a half field of
31.53 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object: see the table.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | magnification | d5 | d8 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 36 | 1.45 | 31.53 | infinity | 0 | 7.40434 | 7.75179 | 38.02909 |
| 2 | not given | not given | not given | 1062.6389 | -0.03333 | 6.32841 | 7.55812 | 39.29868 |
| 3 | not given | not given | not given | 168.8648 | -0.19633 | 1.1551 | 6.62693 | 45.40319 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 115.1525 | 2 | 1.816 / 46.62 | element 1 |
| 2 | 31.1674 | 9 | air |  |
| 3 | -215.844 | 15.85 | 1.5168 / 64.12 | element 2 |
| 4 | 38.1486 | 10.5 | 1.816 / 46.62 | element 3 |
| 5 | -101.0097 | d5 | air |  |
| 6 | 39.4576 | 10.3 | 1.882997 / 40.76 | element 4 |
| 7 | -52.1142 | 2 | 1.71736 / 29.52 | element 5 |
| 8 | 42.9666 | d8 | air |  |
| 9 | infinity | 5 | air | stop |
| 10 | -28.2121 | 2.3 | 1.72825 / 28.46 | element 6 |
| 11 | 233.7456 | 1.6 | air |  |
| 12 | -224.2964 | 2.5 | 1.7433 / 49.32 | element 7, asphere |
| 13 | -1000 | 5.5 | 1.6968 / 55.52 | element 8 |
| 14 | -38.4371 | 0.1 | air |  |
| 15 | 309.0744 | 1.8 | 1.57501 / 41.49 | element 9 |
| 16 | 53.875 | 9.5 | 1.603001 / 65.44 | element 10 |
| 17 | -30.9322 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|---|
| 12 | 194 | -2.0873E-07 | -1.2426E-05 | 2.7998E-09 | -5.1736E-11 | 1.7973E-13 | -8.9748E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.5 | printed | lens table of Table 1 in text.md |
| ih | image height of the chief ray, magnitude | 31.53 deg | 21.6 | mm | 0.432 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
