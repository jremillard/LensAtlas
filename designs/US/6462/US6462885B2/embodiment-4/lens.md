# Zoom lens, 16 elements, 29.01 to 101.35 mm, f/3.77 to 5.8

- lens: US6462885B2/embodiment-4
- source: US6462885B2
- example: Numerical value embodiment 4 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.01 to 101.35
- f_number: 3.77 to 5.8
- half_field_deg: 36.7 to 12.05
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and photographing apparatus having
the same". It has 16 elements and 1 aspheric surface. The focal length is 29.01 to 101.35 mm at
f/3.77 to 5.8, with a half field of 36.7 to 12.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d24 | d30 |
|---|---|---|---|---|---|---|---|
| 1 | 29.01 | 3.77 | 36.7 | 1.8 | 21.08 | 11.12 | 38.98427 |
| 2 | 53.97 | not given | not given | 14.59 | 8.91 | 9.28 | 57.15874 |
| 3 | 101.35 | 5.8 | 12.05 | 29.63 | 1 | 9.18 | 78.55284 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 126.261 | 1.8 | 1.84666 / 23.8 | element 1 |
| 2 | 66.94 | 8 | 1.603112 / 60.6 | element 2 |
| 3 | -282.096 | 0.15 | air |  |
| 4 | 37.686 | 3 | 1.67 / 57.3 | element 3 |
| 5 | 46.991 | d5 | air |  |
| 6 | 33.243 | 1.2 | 1.873996 / 35.3 | element 4 |
| 7 | 14.216 | 6.4 | air |  |
| 8 | -47.453 | 1 | 1.743198 / 49.3 | element 5 |
| 9 | 42.606 | 0.2 | air |  |
| 10 | 25.841 | 4.2 | 1.84666 / 23.8 | element 6 |
| 11 | -62.181 | 1.02 | air |  |
| 12 | -28.083 | 1 | 1.804 / 46.6 | element 7 |
| 13 | -274.061 | d13 | air |  |
| 14 | infinity | 1 | air | stop |
| 15 | 89.494 | 0.9 | 1.784723 / 25.7 | element 8 |
| 16 | 14.136 | 4 | 1.67 / 57.3 | element 9 |
| 17 | -236.326 | 0.2 | air |  |
| 18 | 24.385 | 3.3 | 1.647689 / 33.8 | element 10 |
| 19 | -46.622 | 1 | air |  |
| 20 | -47.442 | 2.4 | 1.84666 / 23.8 | element 11 |
| 21 | -16.552 | 0.9 | 1.739997 / 31.7 | element 12 |
| 22 | -615.178 | 1.8 | air |  |
| 23 | -58.954 | 1.8 | 1.740999 / 52.6 | element 13 |
| 24 | -211.512 | d24 | air | asphere |
| 25 | -30.176 | 3 | 1.548141 / 45.8 | element 14 |
| 26 | -20.181 | 0.2 | air |  |
| 27 | 62.613 | 5 | 1.510091 / 63.6 | element 15 |
| 28 | -33.511 | 2.07 | air |  |
| 29 | -20.285 | 1.4 | 1.84666 / 23.8 | element 16 |
| 30 | -49.47 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 24 | -562.727 | 1.893E-06 | 3.98391E-08 | -7.41272E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.01 | mm | 0.116 | printed | Numerical value embodiment 4 in text.md |
| f_2 | focal length | position 2 | 53.97 | mm | 0.216 | printed | Numerical value embodiment 4 in text.md |
| f_3 | focal length | position 3 | 101.35 | mm | 0.405 | printed | Numerical value embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
