# Zoom lens, 12 elements, 1 to 5.63 mm, f/1.85 to 2.44

- lens: US5134524A/example-1
- source: US5134524A
- example: Example 1, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 5.63
- f_number: 1.85 to 2.44
- half_field_deg: 24.8 to 4.68
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Rear focus type zoom lens". It has 12
elements with spherical surfaces only. The focal length is 1 to 5.63 mm at f/1.85 to 2.44, with a
half field of 24.8 to 4.68 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d11 | d17 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 24.795 | 0.21 | 0.7 | 0.98 | 0.69 | 0.958163 |
| 2 | 2.49 | not given | not given | 2.04 | 0.44 | 0.44 | 0.47 | 1.167989 |
| 3 | 5.63 | 2.44 | 4.685 | 3.12 | 0.29 | 0.11 | 0.88 | 0.764777 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.28 | 0.1529 | 1.80518 / 25.4 | element 1 |
| 2 | 3.833 | 0.5762 | 1.51633 / 64.1 | element 2 |
| 3 | -12.6757 | 0.0235 | air |  |
| 4 | 3.4193 | 0.3881 | 1.65844 / 50.9 | element 3 |
| 5 | 16.4603 | d5 | air |  |
| 6 | 4.9397 | 0.087 | 1.834 / 37.2 | element 4 |
| 7 | 0.8056 | 0.2174 | air |  |
| 8 | -0.8892 | 0.087 | 1.51823 / 59 | element 5 |
| 9 | 1.3628 | 0.25 | 1.84666 / 23.9 | element 6 |
| 10 | -4.0381 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 5.286 | 0.3152 | 1.6968 / 55.5 | element 7 |
| 13 | -1.8972 | 0.0506 | air |  |
| 14 | -1.3783 | 0.087 | 1.80518 / 25.4 | element 8 |
| 15 | -2.7818 | 0.0163 | air |  |
| 16 | 1.5297 | 0.2065 | 1.51633 / 64.1 | element 9 |
| 17 | 2.8053 | d17 | air |  |
| 18 | 3.9497 | 0.087 | 1.84666 / 23.9 | element 10 |
| 19 | 1.6801 | 0.1304 | air |  |
| 20 | 6.0234 | 0.3261 | 1.60311 / 60.7 | element 11 |
| 21 | -2.1193 | 0.0163 | air |  |
| 22 | 2.0315 | 0.3261 | 1.51633 / 64.1 | element 12 |
| 23 | infinity | 0.5435 | air |  |
| 24 | infinity | 0.6522 | 1.51633 / 64.1 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.5 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 2.49 | mm | 0.00996 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 5.63 | mm | 0.0225 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 2.47811). The
  printed spaces have only two decimals.
