# Zoom lens, 18 elements, 24.7 to 73 mm, f/2.9

- lens: US8810918B2/embodiment-1
- source: US8810918B2
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.7 to 73
- f_number: 2.9
- half_field_deg: 42.38 to 16.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Tamron Co., Ltd. from the patent "Large-aperture zoom lens". It has 18 elements and 6
aspheric surfaces. The focal length is 24.7 to 73 mm at f/2.9, with a half field of 42.38 to 16.05
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 14, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d24 | d30 |
|---|---|---|---|---|---|---|---|
| 1 | 24.7 | 2.9 | 42.385 | 3.364 | 19.4664 | 7.2251 | 42.0419 |
| 2 | 42.5 | 2.9 | 26.555 | 19.1939 | 8.281 | 2.9962 | 54.9368 |
| 3 | 73 | 2.9 | 16.05 | 38.1742 | 1.5 | 1.2 | 66.4861 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 284.1445 | 1.5 | 1.84666 / 23.78 | element 1 |
| 2 | 91.1772 | 7.5095 | 1.618 / 63.39 | element 2 |
| 3 | 1369.2772 | 0.2 | air |  |
| 4 | 64.2551 | 6.3394 | 1.83481 / 42.72 | element 3 |
| 5 | 171.2861 | d5 | air |  |
| 6 | 438.645 | 0.3 | 1.5146 / 49.96 | element 4, asphere |
| 7 | 120.1355 | 1 | 1.834 / 37.34 | element 5 |
| 8 | 18.1801 | 8.4904 | air |  |
| 9 | -35.1683 | 1.7068 | 1.72916 / 54.67 | element 6 |
| 10 | 24.1587 | 7 | 1.90366 / 31.31 | element 7 |
| 11 | -53.3407 | 3.3989 | air |  |
| 12 | -21.5164 | 0.8 | 1.497 / 81.61 | element 8 |
| 13 | -41.7143 | d13 | air |  |
| 14 | infinity | 1 | air | stop |
| 15 | 36.5137 | 5.675 | 1.61881 / 63.85 | element 9, asphere |
| 16 | -62.6467 | 0.15 | air | asphere |
| 17 | 329.4506 | 2.7512 | 1.618 / 63.39 | element 10 |
| 18 | -91.4232 | 0.15 | air |  |
| 19 | 841.9823 | 4.8114 | 1.497 / 81.61 | element 11 |
| 20 | -33.0923 | 0.8 | 1.90366 / 31.31 | element 12 |
| 21 | -86.5152 | 2.3149 | air |  |
| 22 | -54.5935 | 1.3 | 1.83441 / 37.28 | element 13, asphere |
| 23 | 38.5158 | 3 | 1.80809 / 22.76 | element 14 |
| 24 | 140.9661 | d24 | air |  |
| 25 | 28.319 | 5.0368 | 1.497 / 81.61 | element 15 |
| 26 | -446.7281 | 1.5 | 1.90366 / 31.31 | element 16 |
| 27 | 61.1653 | 7.3881 | 1.618 / 63.39 | element 17 |
| 28 | -36.7275 | 0.15 | air |  |
| 29 | -187.7616 | 1.7 | 1.8061 / 40.74 | element 18, asphere |
| 30 | 500 | d30 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.45719E-05 | -2.72908E-08 | 1.0745E-10 | -2.85587E-13 |
| 15 | -1.6694 | -4.64766E-08 | 6.37463E-09 | -3.35425E-11 | -4.67493E-15 |
| 16 | 0 | 2.04771E-06 | 1.2645E-08 | -7.89752E-11 | 6.36275E-14 |
| 22 | 0 | 4.90553E-06 | 1.12211E-08 | -9.95818E-11 | 2.1182E-13 |
| 29 | 0 | 5.24453E-06 | -9.59672E-09 | -6.16871E-11 | -1.13177E-13 |
| 30 | 0 | 2.2571E-05 | 9.35597E-09 | -9.31938E-12 | -1.20481E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.7 | mm | 0.0988 | printed | the lens table of Embodiment 1 |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 42.0419 | mm | 0.168 | printed | the lens table of Embodiment 1 |
| f_2 | focal length | position 2 | 42.5 | mm | 0.17 | printed | the lens table of Embodiment 1 |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 54.9368 | mm | 0.22 | printed | the lens table of Embodiment 1 |
| f_3 | focal length | position 3 | 73 | mm | 0.292 | printed | the lens table of Embodiment 1 |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 66.4861 | mm | 0.266 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US08810918-1.zmx` from the page [zooms](https://www.lens-designs.com/photographic-zooms) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
