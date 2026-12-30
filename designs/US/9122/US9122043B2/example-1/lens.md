# Projection zoom lens, 5 elements, 22.28 to 24.5 mm, f/2.4 to 2.54

- lens: US9122043B2/example-1
- source: US9122043B2
- example: Example 1, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: finite
- focal_length_mm: 22.28 to 24.5
- f_number: 2.4 to 2.54
- half_field_deg: 26.805 to 24.4
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Fujifilm from the patent "Projection zoom lens and projection type display
device". It has 5 elements with spherical surfaces only. The focal length is 22.28 to 24.5 mm at
f/2.4 to 2.54, with a half field of 26.805 to 24.4 degrees. The table gives 4 positions.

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
| 1 | 22.28 | 2.4 | 26.805 | 38.96 | 23.29 | 0.008659133 | infinity |
| 2 | 24.5 | 2.54 | 24.4 | 32.35 | 24.55 | 0.01312688 | infinity |
| 3 | not given | not given | not given | 40.13 | 23.29 | 0.00990689 | 2370 |
| 4 | not given | not given | not given | 33.53 | 24.55 | 0.01253231 | 2370 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 151.9699 | 1 | 1.67003 / 47.23 |  |
| 2 | 28.8932 | d2 | air |  |
| 3 | 112.4552 | 10.88 | 1.67003 / 47.23 |  |
| 4 | -51.2846 | 1.55 | air |  |
| 5 | 18.5322 | 7.44 | 1.7725 / 49.60 |  |
| 6 | 26.8465 | 5.34 | air |  |
| 7 | -26.2428 | 5.12 | 1.80809 / 22.76 |  |
| 8 | 17.6779 | 0.44 | air |  |
| 9 | 24.6466 | 3.17 | 1.834 / 37.16 |  |
| 10 | -21.0161 | d10 | air |  |
| 11 | infinity | 1.05 | 1.5168 / 64.20 | plane plate |
| 12 | infinity | 0.69 | air |  |
| 13 | infinity | d13 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.28 | mm | 0.0891 | printed | Table 1 |
| f_2 | focal length | position 2 | 24.5 | mm | 0.098 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that the display side is telecentric. A ray that is parallel to the axis there
  crosses the axis near this surface at the first position.
- The table was read by an AI from the text of the patent and traced before it was taken.
