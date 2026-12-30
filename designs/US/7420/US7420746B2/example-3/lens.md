# Zoom lens, 10 elements, 2.66 to 65.63 mm, f/1.85 to 4.37

- lens: US7420746B2/example-3
- source: US7420746B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.66 to 65.63
- f_number: 1.85 to 4.37
- half_field_deg: 28.95 to 1.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
having the same". It has 10 elements and 2 aspheric surfaces. The focal length is 2.66 to 65.63
mm at f/1.85 to 4.37, with a half field of 28.95 to 1.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d16 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 2.66 | 1.85 | 28.95 | 0.6 | 16.9 | 6.2 | 5.4 | 1.261194 |
| 2 | 13.82 | not given | not given | 11.66 | 5.84 | 3.1 | 8.5 | 1.270613 |
| 3 | 65.63 | 4.37 | 1.3 | 16.4 | 1.1 | 9.39 | 2.21 | 1.329176 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.805 | 0.95 | 1.92286 / 18.9 | element 1 |
| 2 | 16.574 | 3.41 | 1.696797 / 55.5 | element 2 |
| 3 | -12275.062 | 0.2 | air |  |
| 4 | 15.199 | 1.35 | 1.882997 / 40.8 | element 3 |
| 5 | 21.967 | d5 | air |  |
| 6 | 20.561 | 0.55 | 1.882997 / 40.8 | element 4 |
| 7 | 3.432 | 1.89 | air |  |
| 8 | -11.259 | 0.5 | 1.712995 / 53.9 | element 5 |
| 9 | 19.044 | 0.5 | air |  |
| 10 | 7.621 | 1.29 | 1.92286 / 18.9 | element 6 |
| 11 | 15.575 | d11 | air |  |
| 12 | infinity | 1.1 | air | stop |
| 13 | 9.622 | 2.53 | 1.583126 / 59.4 | element 7, asphere |
| 14 | -24.658 | 0.49 | air | asphere |
| 15 | 8.822 | 0.6 | 1.84666 / 23.9 | element 8 |
| 16 | 6.574 | d16 | air |  |
| 17 | 15.045 | 2.68 | 1.696797 / 55.5 | element 9 |
| 18 | -5.495 | 0.5 | 1.84666 / 23.9 | element 10 |
| 19 | -12.002 | d19 | air |  |
| 20 | infinity | 2.13 | 1.51633 / 64.1 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A5 | A7 | A9 |
|---|---|---|---|---|
| 13 | -0.860045 | -7.27199E-06 | 1.79924E-06 | -3.91808E-08 |
| 14 | -21.0746 | 1.56572E-05 | 8.27373E-07 | -1.75531E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.66 | mm | 0.0106 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 13.82 | mm | 0.0553 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 65.63 | mm | 0.263 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
- The formula of the aspheric surfaces cannot be read in the text. The terms A', B', C' and D' are
  taken as the powers 3, 5, 7 and 9: with them Examples 2 and 3 are sharp at the wide end (0.4 to
  0.7 micrometers on the axis), and with even powers they are not.
