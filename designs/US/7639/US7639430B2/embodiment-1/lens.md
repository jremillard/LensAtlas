# Zoom lens, 16 elements, 16.48 to 33.95 mm, f/7.46

- lens: US7639430B2/embodiment-1
- source: US7639430B2
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.48 to 33.95
- f_number: 7.46
- half_field_deg: 52.7 to 32.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 16 elements and 3 aspheric surfaces. The focal length is 16.48 to 33.95 mm at
f/7.46, with a half field of 52.7 to 32.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d15 | d22 | d30 |
|---|---|---|---|---|---|---|---|
| 1 | 16.48 | 7.463068 | 52.7 | 24.19 | 0.8 | 11.03 | 39.7908 |
| 2 | 25.6 | 7.463068 | not given | 8.31 | 7.19 | 4.63 | 49.9044 |
| 3 | 33.95 | 7.463068 | 32.5 | 1.82 | 11.63 | 0.2 | 60.023 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 125.694 | 2 | 1.7725 / 49.6 | element 1, asphere |
| 2 | 22.323 | 8.46 | air |  |
| 3 | 83.965 | 1.8 | 1.6935 / 53.2 | element 2 |
| 4 | 45.445 | 4.95 | air | asphere |
| 5 | -185.919 | 1.2 | 1.7725 / 49.6 | element 3 |
| 6 | 45.233 | 2.67 | air |  |
| 7 | 41.692 | 3.49 | 1.84666 / 23.9 | element 4 |
| 8 | 133.102 | d8 | air |  |
| 9 | 65.389 | 1.3 | 1.80518 / 25.4 | element 5 |
| 10 | 24.732 | 7 | 1.54072 / 47.2 | element 6 |
| 11 | -77.629 | 0.15 | air |  |
| 12 | 45.344 | 2.32 | 1.51633 / 64.1 | element 7 |
| 13 | 95.466 | 4.34 | air |  |
| 14 | 71.584 | 3.4 | 1.71999 / 50.2 | element 8 |
| 15 | -95.385 | d15 | air |  |
| 16 | infinity | 1.5 | air | stop |
| 17 | -98.572 | 1.4 | 1.883 / 40.8 | element 9 |
| 18 | 156.199 | 2.1 | air |  |
| 19 | -42.174 | 1.05 | 1.72342 / 38 | element 10 |
| 20 | 25.07 | 6.84 | 1.84666 / 23.9 | element 11 |
| 21 | -115.748 | 0.5 | air |  |
| 22 | infinity | d22 | air |  |
| 23 | 32.371 | 7.53 | 1.497 / 81.5 | element 12 |
| 24 | -24.237 | 1.2 | 1.84666 / 23.9 | element 13 |
| 25 | -37.055 | 0.2 | air |  |
| 26 | 134.864 | 1.2 | 1.834 / 37.2 | element 14 |
| 27 | 23.381 | 6.06 | 1.497 / 81.5 | element 15 |
| 28 | -91.831 | 0.15 | air |  |
| 29 | -225.022 | 2.5 | 1.6935 / 53.2 | element 16 |
| 30 | -141.436 | d30 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 1.308623E-05 | -1.712362E-08 | 2.283492E-11 | -1.937373E-14 | 7.463068E-18 |
| 4 | 0 | 1.038522E-05 | -4.243209E-09 | -3.649043E-11 | 4.578133E-14 | 0 |
| 30 | 0 | 1.048439E-05 | 1.548601E-08 | 2.614619E-11 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.48 | mm | 0.0659 | printed | the lens table of Embodiment 1 |
| f_2 | focal length | position 2 | 25.6 | mm | 0.102 | printed | the lens table of Embodiment 1 |
| f_3 | focal length | position 3 | 33.95 | mm | 0.136 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US07639430-1.ZMX` from the page [zooms](https://www.lens-designs.com/photographic-zooms) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: thickness of surface 6: 2.67 here, 2.676 there.
