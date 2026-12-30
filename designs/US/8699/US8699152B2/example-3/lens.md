# Projection zoom lens, 16 elements, 1 to 1.86 mm

- lens: US8699152B2/example-3
- source: US8699152B2
- example: Example 3, in text.md
- type: projection lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 1 to 1.86
- half_field_deg: 38.3
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Fujifilm from the patent "Projection zoom lens and projection display
apparatus". It has 16 elements with spherical surfaces only. The focal length is 1 to 1.86 mm, with
a half field of 38.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 17.
- F-number: not given in the text. No expected value depends on it. Use F/2.8 for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d11 | d14 | d16 | d19 | d28 | d32 | object distance |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | not given | 38.3 | 1.075 | 2.011 | 0.17 | 0.767 | 0.531 | -0.001729176 | 283.972 |
| 2 | 1.44 | not given | not given | 0.537 | 1.21 | 1.162 | 0.229 | 1.416 | -0.003561675 | 407.5 |
| 3 | 1.86 | not given | not given | 0.429 | 0.042 | 1.437 | 0.306 | 2.34 | -0.004376982 | 527.336 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.18 | 0.128 | 1.8052 / 25.42 |  |
| 2 | 1.921 | 0.271 | air |  |
| 3 | 2.878 | 0.415 | 1.7725 / 49.60 |  |
| 4 | 15.371 | 0.009 | air |  |
| 5 | 3.075 | 0.094 | 1.7725 / 49.60 |  |
| 6 | 1.305 | 0.394 | air |  |
| 7 | 9.257 | 0.086 | 1.7725 / 49.60 |  |
| 8 | 1.926 | 0.33 | air |  |
| 9 | -4.025 | 0.077 | 1.618 / 63.33 |  |
| 10 | 1.561 | 0.305 | 1.7725 / 49.60 |  |
| 11 | 6.038 | d11 | air |  |
| 12 | 4.337 | 0.086 | 1.8052 / 25.42 |  |
| 13 | 1.355 | 0.541 | 1.8 / 29.84 |  |
| 14 | -5.408 | d14 | air |  |
| 15 | 3.292 | 0.191 | 1.713 / 53.87 |  |
| 16 | -23.235 | d16 | air |  |
| 17 | infinity | 0.086 | air | stop |
| 18 | -3.288 | 0.151 | 1.5174 / 52.43 |  |
| 19 | 28.323 | d19 | air |  |
| 20 | 2.938 | 0.06 | 1.8052 / 25.42 |  |
| 21 | 1.868 | 0.091 | air |  |
| 22 | 20.159 | 0.202 | 1.497 / 81.54 |  |
| 23 | -1.621 | 0.078 | air |  |
| 24 | -1.107 | 0.06 | 1.788 / 47.37 |  |
| 25 | 3.168 | 0.336 | 1.497 / 81.54 |  |
| 26 | -1.668 | 0.009 | air |  |
| 27 | 7.002 | 0.404 | 1.497 / 81.54 |  |
| 28 | -1.538 | d28 | air |  |
| 29 | 8.531 | 0.238 | 1.5891 / 61.14 |  |
| 30 | -4.802 | 0.257 | air |  |
| 31 | infinity | 2.993 | 1.5163 / 64.14 | plane plate |
| 32 | infinity | d32 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 3 |
| f_2 | focal length | position 2 | 1.44 | mm | 0.00576 | printed | Table 3 |
| f_3 | focal length | position 3 | 1.86 | mm | 0.00744 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- The patent prints 0.445, 0.483 and 0.541 as diameters of the variable aperture at the three
  positions. They give the same F-number at every position, as the text says: F/5.6 if they are
  diameters, F/2.8 if they are radii. In US8179607B2, a patent of the same company with an F-number,
  the printed values are radii, so F/2.8 is likely.
- The table was read by an AI from the text of the patent and traced before it was taken.
