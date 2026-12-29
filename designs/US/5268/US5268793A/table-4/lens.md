# Zoom lens, 8 elements, 40.1 to 5.3 mm

- lens: US5268793A/table-4
- source: US5268793A
- example: Table 4, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 40.1 to 5.3
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 8 elements
and one aspheric surface. The focal length is 40.1 to 5.3 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 9.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d9 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 40.1 | not given | not given | 23.021 | 1.4 | 6.5 | 1.7 | 1.458438 |
| 2 | 25 | not given | not given | 18.095 | 6.326 | 2.872 | 5.328 | 1.459021 |
| 3 | 5.3 | not given | not given | 1.2 | 23.221 | 4.142 | 4.058 | 1.46116 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.421 | 1.2 | 1.8335 / 21 | element 1 |
| 2 | 15.69 | 1 | air |  |
| 3 | 17.075 | 3.6 | 1.7725 / 49.77 | element 2 |
| 4 | 613.828 | d4 | air |  |
| 5 | -81.057 | 1 | 1.7725 / 49.77 | element 3 |
| 6 | 6.056 | 2.4 | air |  |
| 7 | 16.019 | 1.9 | 1.8335 / 21 | element 4, conic |
| 8 | 31.512 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 16.062 | 2.7 | 1.7725 / 49.77 | element 5, asphere |
| 11 | -43.357 | 0.1 | air |  |
| 12 | 9.345 | 2.7 | 1.713 / 53.93 | element 6 |
| 13 | 21.779 | 0.8 | air |  |
| 14 | -51.114 | 1.1 | 1.8335 / 21 | element 7 |
| 15 | 12.093 | 1.5 | air |  |
| 16 | -72.833 | 3 | 1.64 / 58.61 | element 8 |
| 17 | -10.16 | d17 | air | conic |
| 18 | infinity | 4.84 | 1.5168 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -0.9 | 0 | 0 | 0 | 0 |
| 10 | 0 | 2.6043E-04 | 4.5238E-06 | -1.1001E-07 | 6.7972E-09 |
| 17 | -0.9 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 40.1 | mm | 0.16 | printed | lens table of Table 4 in text.md |
| f_2 | focal length | position 2 | 25 | mm | 0.1 | printed | lens table of Table 4 in text.md |
| f_3 | focal length | position 3 | 5.3 | mm | 0.051 | printed | lens table of Table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
