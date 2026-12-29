# Zoom lens, 12 elements, 103 to 295.18 mm, f/4.6 to 5.7

- lens: US5241421A/example-11
- source: US5241421A
- example: Example 11, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 103 to 295.18
- f_number: 4.6 to 5.7
- half_field_deg: 11.85 to 4.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 12 elements with spherical
surfaces only. The focal length is 103 to 295.18 mm at f/4.6 to 5.7, with a half field of 11.85 to
4.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 10.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d9 | d14 | d17 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 103 | 4.6 | 11.85 | 5.09 | 30.32 | 4 | 27.36 | 44.620164 |
| 2 | 163.72 | not given | not given | 28.86 | 19.63 | 13.17 | 19.28 | 53.749789 |
| 3 | 295.18 | 5.7 | 4.2 | 53.59 | 9.34 | 21.87 | 2.46 | 71.61764 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 143.702 | 2.7 | 1.80518 / 25.4 | element 1 |
| 2 | 82.618 | 7.2 | 1.48749 / 70.2 | element 2 |
| 3 | -195.67 | 0.2 | air |  |
| 4 | 59.892 | 4.4 | 1.48749 / 70.2 | element 3 |
| 5 | 134.744 | d5 | air |  |
| 6 | -99.755 | 1.3 | 1.83481 / 42.7 | element 4 |
| 7 | 28.536 | 2.42 | air |  |
| 8 | 34.301 | 3.6 | 1.78472 / 25.7 | element 5 |
| 9 | 415.447 | d9 | air |  |
| 10 | infinity | 6.5 | air | stop |
| 11 | -206.016 | 1.6 | 1.84666 / 23.9 | element 6 |
| 12 | 134.483 | 2.6 | air |  |
| 13 | 142.033 | 5.3 | 1.6172 / 54 | element 7 |
| 14 | -38.583 | d14 | air |  |
| 15 | 39.05 | 6.5 | 1.48749 / 70.2 | element 8 |
| 16 | -38.92 | 1.4 | 1.834 / 37.2 | element 9 |
| 17 | -101.882 | d17 | air |  |
| 18 | 596.864 | 1.1 | 1.83481 / 42.7 | element 10 |
| 19 | 39.37 | 1.15 | air |  |
| 20 | -207.111 | 2.7 | 1.78472 / 25.7 | element 11 |
| 21 | -21.199 | 1.1 | 1.883 / 40.8 | element 12 |
| 22 | -812 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 103 | mm | 0.412 | printed | lens table of Example 11 in text.md |
| f_2 | focal length | position 2 | 163.72 | mm | 0.655 | printed | lens table of Example 11 in text.md |
| f_3 | focal length | position 3 | 295.18 | mm | 1.18 | printed | lens table of Example 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The heading prints F = 102 - 295 for this example, the table of spaces 103.00 to 295.18. The
  spaces give the second.
