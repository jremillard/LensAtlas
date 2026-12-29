# Zoom lens, 7 elements, 40.1 to 5.3 mm

- lens: US5268793A/table-3
- source: US5268793A
- example: Table 3, in text.md
- type: zoom lens
- elements: 7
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

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 7 elements
and 2 aspheric surfaces. The focal length is 40.1 to 5.3 mm. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d8 | d9 | d15 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 40.1 | not given | not given | 22.633 | 1.4 | 6.5 | 1.7 | 4.034748 |
| 2 | 25 | not given | not given | 18.35 | 5.684 | 3.366 | 4.834 | 4.034891 |
| 3 | 5.3 | not given | not given | 1.2 | 22.833 | 4.507 | 3.693 | 4.035884 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.497 | 1.2 | 1.8335 / 21 | element 1 |
| 2 | 15.787 | 1 | air |  |
| 3 | 17.175 | 3.6 | 1.7725 / 49.77 | element 2 |
| 4 | 651.254 | d4 | air |  |
| 5 | -83.008 | 1 | 1.7725 / 49.77 | element 3 |
| 6 | 6.054 | 2.4 | air |  |
| 7 | 15.967 | 1.9 | 1.8335 / 21 | element 4, conic |
| 8 | 31.154 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 27.356 | 2.7 | 1.7725 / 49.77 | element 5, asphere |
| 11 | -35.609 | 3 | air |  |
| 12 | 41.327 | 1.1 | 1.8335 / 21 | element 6 |
| 13 | 11.925 | 1.5 | air |  |
| 14 | 20.469 | 3.7 | 1.60311 / 60.74 | element 7 |
| 15 | -10.089 | d15 | air | asphere |
| 16 | infinity | 4.84 | 1.5168 / 64.2 |  |
| 17 | infinity | 2.6 | air |  |
| 18 | infinity | 0.59 | 1.5168 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -0.9 | 0 | 0 | 0 | 0 |
| 10 | -0.9 | 2.364E-04 | 1.0225E-05 | -5.5733E-07 | 1.9161E-08 |
| 15 | -0.9 | 7.1074E-05 | -2.2303E-06 | 7.4298E-08 | -1.3262E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 40.1 | mm | 0.16 | printed | lens table of Table 3 in text.md |
| f_2 | focal length | position 2 | 25 | mm | 0.1 | printed | lens table of Table 3 in text.md |
| f_3 | focal length | position 3 | 5.3 | mm | 0.051 | printed | lens table of Table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
