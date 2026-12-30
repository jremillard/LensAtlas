# Zoom lens, 13 elements, 17 to 55 mm, f/3.44 to 4

- lens: US9904044B2/embodiment-6
- source: US9904044B2
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 17 to 55
- f_number: 3.44 to 4
- half_field_deg: 41.04 to 15.06
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 13 elements and 3 aspheric surfaces. The focal length is 17 to 55 mm at
f/3.44 to 4, with a half field of 41.04 to 15.06 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 12 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d6 | d11 | d17 | d19 | d24 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 17 | 3.44 | 41.04 | 29.28 | 36.41 | 1.98 | 5.15 | 1 | 45.951133 |
| 2 | 35 | 3.75 | 22.92 | 36.15 | 7.33 | 24.19 | 2.65 | 3.5 | 45.948776 |
| 3 | 55 | 4 | 15.06 | 26.78 | 1.7 | 39.18 | 0.57 | 5.58 | 45.942368 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 105.156 | 2.7 | 1.496999 / 81.54 | element 1, asphere |
| 2 | 24.557 | d2 | air |  |
| 3 | -79.541 | 1.5 | 1.740999 / 52.64 | element 2 |
| 4 | 100.713 | 3.59 | air |  |
| 5 | 100.339 | 3.68 | 1.698947 / 30.13 | element 3 |
| 6 | -1203.013 | d6 | air |  |
| 7 | 62.92 | 7.59 | 1.618 / 63.33 | element 4 |
| 8 | -42.666 | 1.35 | 1.85478 / 24.8 | element 5 |
| 9 | -108.523 | 0.2 | air |  |
| 10 | 73.558 | 7.56 | 1.496999 / 81.54 | element 6, asphere |
| 11 | -56.908 | d11 | air |  |
| 12 | infinity | 2.9 | air | stop |
| 13 | -55.809 | 0.8 | 1.658441 / 50.88 | element 7 |
| 14 | 15.148 | 2.12 | 1.92286 / 18.9 | element 8 |
| 15 | 41.652 | 3.18 | air |  |
| 16 | -19.79 | 1.5 | 1.8 / 29.84 | element 9 |
| 17 | -261.806 | d17 | air |  |
| 18 | 192.872 | 3.54 | 1.496999 / 81.54 | element 10, asphere |
| 19 | -18.94 | d19 | air |  |
| 20 | 160.222 | 6.54 | 1.59522 / 67.74 | element 11 |
| 21 | -13.803 | 0.9 | 1.91082 / 35.25 | element 12 |
| 22 | -37.294 | 0.2 | air |  |
| 23 | 146.359 | 4.47 | 1.59522 / 67.74 | element 13 |
| 24 | -64.006 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 2.99107 | 4.02739E-06 | -8.89153E-10 | 1.66414E-12 | -1.31092E-15 | 8.65049E-19 |
| 10 | 0 | -3.86204E-06 | 2.47475E-09 | -2.42565E-11 | 9.35867E-14 | -1.366E-16 |
| 18 | 0 | 6.13749E-06 | 2.62274E-08 | 8.14687E-10 | -1.197E-11 | 5.17898E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17 | mm | 0.068 | printed | lens table of Embodiment 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 45.95 | mm | 0.184 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | lens table of Embodiment 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 45.95 | mm | 0.184 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 55 | mm | 0.22 | printed | lens table of Embodiment 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 45.95 | mm | 0.184 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
