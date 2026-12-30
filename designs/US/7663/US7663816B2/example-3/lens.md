# Camera lens, 8 elements, 35.863 mm, f/1.45

- lens: US7663816B2/example-3
- source: US7663816B2
- example: Example 3, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35.863
- f_number: 1.45
- half_field_deg: 31.63
- wavelength_um: 0.5876
- reading: program
- magnification: 0 to -0.19377

## Description

A camera lens by Nikon Corporation from the patent "Wide-angle lens and imaging apparatus". It has 8
elements and one aspheric surface. The focal length is 35.863 mm at f/1.45, with a half field of
31.63 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object: see the table.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | magnification | d5 | d9 | d16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 35.863 | 1.45 | 31.63 | infinity | 0 | 7.33728 | 8.77498 | 38.02739 |
| 2 | not given | not given | not given | 1057.9657 | -0.03333 | 6.24723 | 8.55697 | 39.33545 |
| 3 | not given | not given | not given | 169.9604 | -0.19377 | 1.09482 | 7.52649 | 45.51834 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 288.3227 | 2 | 1.804 / 46.57 | element 1 |
| 2 | 36.4653 | 10.25 | air |  |
| 3 | -529.3405 | 15.85 | 1.5168 / 64.12 | element 2 |
| 4 | 42.7147 | 10.5 | 1.816 / 46.62 | element 3 |
| 5 | -108.9838 | d5 | air |  |
| 6 | infinity | 0 | air | stop |
| 7 | 43.202 | 10.3 | 1.882997 / 40.76 | element 4 |
| 8 | -58.6098 | 2 | 1.71736 / 29.52 | element 5 |
| 9 | 65.8121 | d9 | air |  |
| 10 | infinity | 6 | air |  |
| 11 | -27.7348 | 2.3 | 1.84666 / 23.78 | element 6 |
| 12 | 131.7181 | 1.8 | air |  |
| 13 | -285.66 | 7.3 | 1.6935 / 53.18 | element 7, asphere |
| 14 | -42.1982 | 0.1 | air |  |
| 15 | 347.7121 | 7.5 | 1.7481 / 52.28 | element 8 |
| 16 | -31.1227 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | 322.5315 | -1.1761E-05 | -7.7751E-09 | 3.1745E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.863 | mm | 0.143 | printed | lens table of Example 3 in text.md |
| ih | image height of the chief ray, magnitude | 31.63 deg | 21.6 | mm | 0.432 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
