# Zoom lens, 6 elements, 75 to 107 mm

- lens: US7295378B2/embodiment-1
- source: US7295378B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 75 to 107
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom optical system". It has 6 elements and
one aspheric surface. The focal length is 75 to 107 mm. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 13, diameter 40.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d6 | d10 | d12 | d14 |
|---|---|---|---|---|---|---|---|---|
| 1 | 75 | not given | not given | 3.3346 | 12.2233 | 0.1 | 36.7192 | -239.882788 |
| 2 | 82.989 | not given | not given | 10.64884 | 13.11322 | 3.475127 | 26.4693 | -239.808949 |
| 3 | 90.949 | not given | not given | 18.5032 | 11.6902 | 6.46482 | 18.6893 | -239.742702 |
| 4 | 98.897 | not given | not given | 26.8121 | 8.44373 | 9.03665 | 13.0886 | -239.680218 |
| 5 | 107 | not given | not given | 36.1109 | 3.07643 | 10.9228 | 10 | -239.621042 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 111.5325793 | 3.741963833 | 1.6297 / 58.5299 | element 1 |
| 2 | -102.6903231 | 0.1 | air |  |
| 3 | 29.90536906 | 8.889701454 | 1.587387 / 60.8568 | element 2 |
| 4 | 25.34858207 | d4 | air |  |
| 5 | 248.6520381 | 3 | 1.614453 / 60.6324 | element 3 |
| 6 | -126.4800272 | d6 | air |  |
| 7 | -24.61105688 | 7.570898884 | 1.747787 / 31.7958 | element 4 |
| 8 | 151.2002378 | 4.937420668 | air |  |
| 9 | 338.0288296 | 10.95265452 | 1.493233 / 69.7721 | element 5 |
| 10 | -29.36925004 | d10 | air |  |
| 11 | 350.6016197 | 5.460926246 | 1.619161 / 60.3876 | element 6 |
| 12 | -83.06598823 | d12 | air | asphere |
| 13 | infinity | 240 | air | stop |
| 14 | -240 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 12 | -3.534751 | -3.23263E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 75 | mm | 0.3 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 82.989 | mm | 0.332 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 90.949 | mm | 0.364 | printed | lens table of Embodiment 1 in text.md |
| f_4 | focal length | position 4 | 98.897 | mm | 0.396 | printed | lens table of Embodiment 1 in text.md |
| f_5 | focal length | position 5 | 107 | mm | 0.428 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the patent prints an aperture stop diameter of 40.0 mm but does not mark its surface.
  Surface 13 is the only plane surface in air, so it is taken as the stop.
