# Zoom lens, 8 elements, 39.15 to 104.75 mm, f/4.14 to 8.26

- lens: US5574599A/example-2
- source: US5574599A
- example: Example 2, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.15 to 104.75
- f_number: 4.14 to 8.26
- half_field_deg: 28.95 to 11.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and zooming method". It has 8
elements with spherical surfaces only. The focal length is 39.15 to 104.75 mm at f/4.14 to 8.26,
with a half field of 28.95 to 11.65 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d12 | d16 |
|---|---|---|---|---|---|---|
| 1 | 39.15 | 4.14 | 28.95 | 21.8 | 12.16 | 19.626578 |
| 2 | 50 | not given | not given | 14.51 | 10.77 | 27.340322 |
| 3 | 104.75 | 8.26 | 11.65 | 0.8 | 6.35 | 66.341689 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -139.371 | 1.35 | 1.79952 | element 1 |
| 2 | 21.524 | 2.47 | air |  |
| 3 | 25.407 | 3.2 | 1.80518 / 25.4 | element 2 |
| 4 | 81.567 | d4 | air |  |
| 5 | 46.286 | 2.7 | 1.48749 / 70.2 | element 3 |
| 6 | -46.286 | 0.15 | air |  |
| 7 | 16.812 | 4.75 | 1.51633 / 64.2 | element 4 |
| 8 | 72.069 | 0.76 | air |  |
| 9 | -64.911 | 5.9 | 1.84666 / 23.9 | element 5 |
| 10 | 19.241 | 0.48 | air |  |
| 11 | 32.267 | 3.54 | 1.69895 / 30.1 | element 6 |
| 12 | -32.267 | d12 | air |  |
| 13 | -33.112 | 2.5 | 1.69895 / 30.1 | element 7 |
| 14 | -20.889 | 5.95 | air |  |
| 15 | -16.995 | 1.2 | 1.713 / 53.8 | element 8 |
| 16 | -72.147 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.15 | mm | 0.157 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 104.75 | mm | 0.419 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The Abbe number 4.22 of element 1 is a misprint, probably for 42.2. It is left as printed.
