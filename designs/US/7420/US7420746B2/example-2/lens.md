# Zoom lens, 10 elements, 2.35 to 92.79 mm, f/2.06 to 4.5

- lens: US7420746B2/example-2
- source: US7420746B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.35 to 92.79
- f_number: 2.06 to 4.5
- half_field_deg: 32 to 0.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
having the same". It has 10 elements and 2 aspheric surfaces. The focal length is 2.35 to 92.79
mm at f/2.06 to 4.5, with a half field of 32 to 0.9 degrees. The table gives 3 positions.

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
| 1 | 2.35 | 2.06 | 32 | 0.65 | 23.1 | 7.31 | 5.69 | 1.247857 |
| 2 | 14.91 | not given | not given | 16.49 | 7.26 | 3.5 | 9.49 | 1.248255 |
| 3 | 92.79 | 4.5 | 0.9 | 22.65 | 1.1 | 10.8 | 2.19 | 1.246062 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.609 | 1.1 | 1.84666 / 23.9 | element 1 |
| 2 | 19.994 | 5.32 | 1.696797 / 55.5 | element 2 |
| 3 | -517.036 | 0.2 | air |  |
| 4 | 19.228 | 1.95 | 1.712995 / 53.9 | element 3 |
| 5 | 30.836 | d5 | air |  |
| 6 | 32.447 | 0.6 | 1.882997 / 40.8 | element 4 |
| 7 | 4.188 | 2.04 | air |  |
| 8 | -29.415 | 0.6 | 1.712995 / 53.9 | element 5 |
| 9 | 8.471 | 0.74 | air |  |
| 10 | 7.381 | 1.3 | 1.92286 / 18.9 | element 6 |
| 11 | 14.649 | d11 | air |  |
| 12 | infinity | 1.1 | air | stop |
| 13 | 10.789 | 2.55 | 1.583126 / 59.4 | element 7, asphere |
| 14 | -31.463 | 0.54 | air | asphere |
| 15 | 9.849 | 0.6 | 1.84666 / 23.9 | element 8 |
| 16 | 7.483 | d16 | air |  |
| 17 | 13.608 | 2.74 | 1.563839 / 60.7 | element 9 |
| 18 | -4.836 | 0.7 | 1.84666 / 23.9 | element 10 |
| 19 | -8.38 | d19 | air |  |
| 20 | infinity | 2.13 | 1.51633 / 64.1 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A5 | A7 | A9 |
|---|---|---|---|---|
| 13 | -0.991076 | -2.11851E-05 | 2.76243E-06 | -2.40692E-07 |
| 14 | -23.4787 | -5.33175E-06 | 1.54483E-06 | -2.45265E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.35 | mm | 0.0094 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 14.91 | mm | 0.0596 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 92.79 | mm | 0.371 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
- The formula of the aspheric surfaces cannot be read in the text. The terms A', B', C' and D' are
  taken as the powers 3, 5, 7 and 9: with them Examples 2 and 3 are sharp at the wide end (0.4 to
  0.7 micrometers on the axis), and with even powers they are not.
