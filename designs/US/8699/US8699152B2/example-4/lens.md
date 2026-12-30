# Projection zoom lens, 15 elements, 1 to 2 mm

- lens: US8699152B2/example-4
- source: US8699152B2
- example: Example 4, in text.md
- type: projection lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 1 to 2
- half_field_deg: 37.7
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Fujifilm from the patent "Projection zoom lens and projection display
apparatus". It has 15 elements with spherical surfaces only. The focal length is 1 to 2 mm, with a
half field of 37.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 15.
- F-number: not given in the text. No expected value depends on it. Use F/2.8 for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d12 | d14 | d17 | d26 | d30 | object distance |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | not given | 37.7 | 1.026 | 2.393 | 0.124 | 0.597 | 0.03 | -0.0006761985 | 278.35 |
| 2 | 1.44 | not given | not given | 0.344 | 1.591 | 1.204 | 0.159 | 0.871 | -0.001136868 | 399.43 |
| 3 | 2 | not given | not given | 0.1679 | 0.0204 | 1.6465 | 0.2621 | 2.0709 | -0.001664504 | 516.892 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.551 | 0.481 | 1.7292 / 54.68 |  |
| 2 | 11.772 | 0.008 | air |  |
| 3 | 3.255 | 0.105 | 1.755 / 52.32 |  |
| 4 | 1.536 | 0.569 | air |  |
| 5 | -27.174 | 0.084 | 1.8052 / 25.42 |  |
| 6 | 1.804 | 0.448 | air |  |
| 7 | -3.918 | 0.837 | 1.8061 / 33.27 |  |
| 8 | -2.188 | 0.084 | 1.5163 / 64.14 |  |
| 9 | 6.214 | d9 | air |  |
| 10 | 3.409 | 0.084 | 1.8052 / 25.42 |  |
| 11 | 1.438 | 0.555 | 1.8 / 29.84 |  |
| 12 | -11.26 | d12 | air |  |
| 13 | 2.998 | 0.232 | 1.6516 / 58.55 |  |
| 14 | -31.051 | d14 | air |  |
| 15 | infinity | 0.084 | air | stop |
| 16 | -2.503 | 0.054 | 1.6259 / 35.70 |  |
| 17 | -8.194 | d17 | air |  |
| 18 | 2.459 | 0.211 | 1.7995 / 42.22 |  |
| 19 | 1.633 | 0.108 | air |  |
| 20 | -15.883 | 0.175 | 1.497 / 81.54 |  |
| 21 | -1.511 | 0.082 | air |  |
| 22 | -0.995 | 0.059 | 1.7859 / 44.20 |  |
| 23 | 3.62 | 0.322 | 1.497 / 81.54 |  |
| 24 | -1.513 | 0.008 | air |  |
| 25 | 9.298 | 0.417 | 1.497 / 81.54 |  |
| 26 | -1.432 | d26 | air |  |
| 27 | 7.207 | 0.256 | 1.618 / 63.33 |  |
| 28 | -4.484 | 0.376 | air |  |
| 29 | infinity | 2.934 | 1.5163 / 64.14 | plane plate |
| 30 | infinity | d30 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 4 |
| f_2 | focal length | position 2 | 1.44 | mm | 0.00576 | printed | Table 4 |
| f_3 | focal length | position 3 | 2 | mm | 0.008 | printed | Table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- The patent prints 0.409, 0.438 and 0.504 as diameters of the variable aperture at the three
  positions. They give the same F-number at every position, as the text says: F/5.6 if they are
  diameters, F/2.8 if they are radii. In US8179607B2, a patent of the same company with an F-number,
  the printed values are radii, so F/2.8 is likely.
- The table was read by an AI from the text of the patent and traced before it was taken.
