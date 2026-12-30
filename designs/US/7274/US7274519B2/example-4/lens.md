# Zoom lens, 12 elements, 50.18 to 193.99 mm, f/4.5 to 6.18

- lens: US7274519B2/example-4
- source: US7274519B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 50.18 to 193.99
- f_number: 4.5 to 6.18
- half_field_deg: 17 to 4.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 12 elements with
spherical surfaces only. The focal length is 50.18 to 193.99 mm at f/4.5 to 6.18, with a half field
of 17 to 4.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d21 |
|---|---|---|---|---|---|---|
| 1 | 50.18 | 4.5 | 17 | 1.6 | 22 | 38.481468 |
| 2 | 134.9 | not given | not given | 32.7 | 7 | 52.273385 |
| 3 | 193.99 | 6.18 | 4.3 | 37.9 | 0.5 | 62.677116 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 150.4 | 1 | 1.834 / 37.2 | element 1 |
| 2 | 57.65 | 6.3 | 1.497 / 81.6 | element 2 |
| 3 | -88 | 0.1 | air |  |
| 4 | 46.35 | 2.9 | 1.4875 / 70.2 | element 3 |
| 5 | 92.7 | d5 | air |  |
| 6 | -4016.78 | 1 | 1.4875 / 70.2 | element 4 |
| 7 | 29.09 | 3.5 | air |  |
| 8 | -26.18 | 1 | 1.6204 / 60.3 | element 5 |
| 9 | 24.23 | 2.9 | 1.7552 / 27.5 | element 6 |
| 10 | 149.49 | d10 | air |  |
| 11 | infinity | 1.5 | air | stop |
| 12 | 48.83 | 3 | 1.6204 / 60.3 | element 7 |
| 13 | -63.62 | 0.1 | air |  |
| 14 | 31.49 | 4.2 | 1.5638 / 60.7 | element 8 |
| 15 | -35.71 | 1 | 1.7552 / 27.5 | element 9 |
| 16 | 164.88 | 24.9 | air |  |
| 17 | 40.25 | 1 | 1.744 / 44.8 | element 10 |
| 18 | 14.07 | 3.8 | 1.575 / 41.5 | element 11 |
| 19 | -60.17 | 1.6 | air |  |
| 20 | -24.08 | 1.5 | 1.6779 / 50.7 | element 12 |
| 21 | -164.62 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 50.18 | mm | 0.201 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.5 | mm | 0.154 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 134.9 | mm | 0.54 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 193.99 | mm | 0.776 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
