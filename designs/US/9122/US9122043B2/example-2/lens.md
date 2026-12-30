# Projection zoom lens, 5 elements, 22.19 to 24.41 mm, f/2.4 to 2.55

- lens: US9122043B2/example-2
- source: US9122043B2
- example: Example 2, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: finite
- focal_length_mm: 22.19 to 24.41
- f_number: 2.4 to 2.55
- half_field_deg: 26.89 to 24.495
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Fujifilm from the patent "Projection zoom lens and projection type display
device". It has 5 elements with spherical surfaces only. The focal length is 22.19 to 24.41 mm at
f/2.4 to 2.55, with a half field of 26.89 to 24.495 degrees. The table gives 4 positions.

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
| 1 | 22.19 | 2.4 | 26.89 | 33.44 | 23.29 | -0.005560376 | infinity |
| 2 | 24.41 | 2.55 | 24.495 | 28.51 | 24.71 | -0.006259259 | infinity |
| 3 | not given | not given | not given | 34.22 | 23.29 | -0.005699962 | 2370 |
| 4 | not given | not given | not given | 29.29 | 24.71 | -0.00642815 | 2370 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 131.1194 | 1.5 | 1.67003 / 47.23 |  |
| 2 | 23.6836 | d2 | air |  |
| 3 | 153.5265 | 3.66 | 1.7725 / 49.60 |  |
| 4 | -44.9831 | 0.2 | air |  |
| 5 | 17.2971 | 6.29 | 1.67003 / 47.23 |  |
| 6 | 30.1714 | 5.16 | air |  |
| 7 | -33.5518 | 5.36 | 1.78472 / 25.68 |  |
| 8 | 17.1668 | 0.44 | air |  |
| 9 | 28.3402 | 4.71 | 1.7725 / 49.60 |  |
| 10 | -21.63 | d10 | air |  |
| 11 | infinity | 1.05 | 1.5168 / 64.20 | plane plate |
| 12 | infinity | 0.7 | air |  |
| 13 | infinity | d13 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.19 | mm | 0.0888 | printed | Table 2 |
| f_2 | focal length | position 2 | 24.41 | mm | 0.0976 | printed | Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that the display side is telecentric. A ray that is parallel to the axis there
  crosses the axis near this surface at the first position.
- The table was read by an AI from the text of the patent and traced before it was taken.
