# Camera lens, 9 elements, 34.41 mm, f/2.88

- lens: US7715118B2/embodiment-1
- source: US7715118B2
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 34.41
- f_number: 2.88
- half_field_deg: 23.4
- wavelength_um: 0.5876
- reading: program
- magnification: 0 to -1

## Description

A camera lens by Hoya Corporation from the patent "Macro lens system". It has 9 elements with
spherical surfaces only. The focal length is 34.41 mm at f/2.88, with a half field of 23.4 degrees.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object: see the table.
- Stop: 4.005 behind surface 7, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | magnification | d13 |
|---|---|---|---|---|---|---|
| 1 | 34.41 | 2.88 | 23.4 | infinity | 0 | 1 |
| 2 | not given | not given | not given | 64.05 | -0.5 | 12.57 |
| 3 | not given | not given | not given | 29.62 | -1 | 24.13 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.593 | 3.2 | 1.80518 / 25.4 | element 1 |
| 2 | 51.8 | 0.44 | air |  |
| 3 | 26.8 | 1.68 | 1.7859 / 44.2 | element 2 |
| 4 | 11.117 | 11.89 | air |  |
| 5 | 41.849 | 5.97 | 1.7725 / 49.6 | element 3 |
| 6 | -14.155 | 1.3 | 1.54814 / 45.8 | element 4 |
| 7 | 87.954 | 8.43 | air |  |
| 8 | -25.42 | 1.2 | 1.74077 / 27.8 | element 5 |
| 9 | 63.19 | 1.2 | air |  |
| 10 | -76.294 | 3.12 | 1.62041 / 60.3 | element 6 |
| 11 | -18.874 | 0.2 | air |  |
| 12 | 46.415 | 3.22 | 1.741 / 52.7 | element 7 |
| 13 | -46.415 | d13 | air |  |
| 14 | -265.321 | 1.2 | 1.7725 / 49.6 | element 8 |
| 15 | 38.543 | 0.62 | air |  |
| 16 | 61.3 | 2.85 | 1.54814 / 45.8 | element 9 |
| 17 | -61.3 | 38.72 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 34.41 | mm | 0.138 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US007715118_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The patent also prints these spaces for other positions, mostly close focus. Only the first column
  is used here: d13 = 1, 29.593, 3.2, 1.80518, 25.4, 2, 51.8, 0.44.
- The patent has the diaphragm 4.425 in front of surface 8.
- Object distances of positions 2 and 3: calculated here so that the image stays on the film. The
  printed magnifications then follow, which confirms the spaces.
