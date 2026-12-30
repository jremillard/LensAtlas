# Zoom lens, 9 elements, 56.81 to 193.97 mm, f/4.28 to 6.49

- lens: US10754131B2/embodiment-2
- source: US10754131B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 56.81 to 193.97
- f_number: 4.28 to 6.49
- half_field_deg: 13.52 to 4.03
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
9 elements and 4 aspheric surfaces. The focal length is 56.81 to 193.97 mm at f/4.28 to 6.49, with a
half field of 13.52 to 4.03 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d7 | d14 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 56.81 | 4.28 | 13.52 | 6.61 | 48.16 | 14.53 | 43.99 |
| 2 | 120 | 6.49 | 6.49 | 46.23 | 19.13 | 16.85 | 70.7 |
| 3 | 193.97 | 6.49 | 4.03 | 63.12 | 0.89 | 35.11 | 70.68 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.751 | 2.87 | 1.43875 / 94.7 | element 1 |
| 2 | 41.624 | 0.15 | air |  |
| 3 | 36.635 | 1.98 | 1.60209 / 27 | element 2, asphere |
| 4 | 32.586 | d4 | air | asphere |
| 5 | -58.633 | 0.8 | 1.7725 / 49.6 | element 3 |
| 6 | 36.359 | 2.34 | 2.00069 / 25.5 | element 4 |
| 7 | 91.649 | d7 | air |  |
| 8 | infinity | 2.2 | air |  |
| 9 | 28.745 | 6.36 | 1.497 / 81.5 | element 5 |
| 10 | -60.396 | 1 | 2.00272 / 19.3 | element 6 |
| 11 | -121.42 | 11.26 | air |  |
| 12 | infinity | 0.1 | air |  |
| 13 | 23.893 | 2.57 | 1.5311 / 55.9 | element 7, asphere |
| 14 | 36.366 | d14 | air | asphere |
| 15 | -1434.859 | 1.6 | 2.00069 / 25.5 | element 8 |
| 16 | -37.229 | 1.83 | air |  |
| 17 | -30.189 | 0.7 | 1.8061 / 33.3 | element 9 |
| 18 | 64.188 | 4 | air |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 1.49527E-05 | 2.03514E-08 | -1.19928E-10 | 3.74233E-13 | -3.03486E-16 |
| 4 | 0 | 1.7541E-05 | 2.96142E-08 | -1.50998E-10 | 4.99115E-13 | -3.21362E-16 |
| 13 | 0 | 2.91043E-05 | 1.74713E-07 | -3.10705E-10 | 3.27734E-12 | 4.95261E-15 |
| 14 | 0 | 4.9517E-05 | 2.29269E-07 | -3.51186E-10 | 4.65228E-12 | 9.88556E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 56.81 | mm | 0.227 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface with power | position 1 | 47.99 | mm | 0.192 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 120 | mm | 0.48 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface with power | position 2 | 74.7 | mm | 0.299 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 193.97 | mm | 0.776 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface with power | position 3 | 74.68 | mm | 0.299 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
