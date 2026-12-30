# Projection zoom lens, 5 elements, 21.88 to 24.07 mm, f/2.4 to 2.55

- lens: US9122043B2/example-3
- source: US9122043B2
- example: Example 3, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: finite
- focal_length_mm: 21.88 to 24.07
- f_number: 2.4 to 2.55
- half_field_deg: 27.235 to 24.815
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Fujifilm from the patent "Projection zoom lens and projection type display
device". It has 5 elements with spherical surfaces only. The focal length is 21.88 to 24.07 mm at
f/2.4 to 2.55, with a half field of 27.235 to 24.815 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 2. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d10 | d13 | object distance |
|---|---|---|---|---|---|---|---|
| 1 | 21.88 | 2.4 | 27.235 | 31.93 | 23.29 | 0.006090776 | infinity |
| 2 | 24.07 | 2.55 | 24.815 | 27.23 | 24.71 | 0.008071218 | infinity |
| 3 | not given | not given | not given | 32.65 | 23.29 | 0.006482513 | 2370 |
| 4 | not given | not given | not given | 27.95 | 24.71 | 0.008545132 | 2370 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 128.5493 | 1.4 | 1.67003 / 47.23 |  |
| 2 | 22.8607 | d2 | air |  |
| 3 | 224.2986 | 3.54 | 1.7725 / 49.60 |  |
| 4 | -41.6267 | 0.2 | air |  |
| 5 | 17.4353 | 6.58 | 1.67003 / 47.23 |  |
| 6 | 32.9717 | 4.56 | air |  |
| 7 | -33.1782 | 6.21 | 1.80518 / 25.42 |  |
| 8 | 17.7664 | 0.44 | air |  |
| 9 | 29.8904 | 4.13 | 1.7725 / 49.60 |  |
| 10 | -20.716 | d10 | air |  |
| 11 | infinity | 1.05 | 1.5168 / 64.20 | plane plate |
| 12 | infinity | 0.69 | air |  |
| 13 | infinity | d13 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 21.88 | mm | 0.0875 | printed | Table 3 |
| f_2 | focal length | position 2 | 24.07 | mm | 0.0963 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that the display side is telecentric. A ray that is parallel to the axis there
  crosses the axis near this surface at the first position.
- The table was read by an AI from the text of the patent and traced before it was taken.
