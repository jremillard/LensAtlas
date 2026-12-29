# Zoom lens, 8 elements, 36 to 77.6 mm, f/4.1 to 5.9

- lens: US5539581A/example-3
- source: US5539581A
- example: Example 3, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 77.6
- f_number: 4.1 to 5.9
- half_field_deg: 32.5 to 15.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corp. from the patent "Zoom lens system". It has 8 elements with spherical
surfaces only. The focal length is 36 to 77.6 mm at f/4.1 to 5.9, with a half field of 32.5 to 15.6
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 7. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d16 |
|---|---|---|---|---|---|
| 1 | 36 | 4.1 | 32.5 | 26.3978 | 48.0732 |
| 2 | 50 | not given | not given | 13.8897 | 60.2499 |
| 3 | 77.6 | 5.9 | 15.6 | 2.45 | 84.2554 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.44 | 1.6 | 1.79631 / 40.9 | element 1 |
| 2 | 18.116 | 7 | air |  |
| 3 | -87.699 | 1.5 | 1.80411 / 46.5 | element 2 |
| 4 | 47.209 | 1.05 | air |  |
| 5 | 33.197 | 4.2 | 1.79504 / 28.6 | element 3 |
| 6 | -339.433 | d6 | air |  |
| 7 | 28.265 | 2.5 | 1.62041 / 60.1 | element 4 |
| 8 | 91.597 | 0.1 | air |  |
| 9 | 29.316 | 2.5 | 1.6968 / 55.6 | element 5 |
| 10 | 108.3 | 0.1 | air |  |
| 11 | 21.553 | 6.35 | 1.4645 / 65.7 | element 6 |
| 12 | -51.079 | 1.8 | 1.80384 / 33.9 | element 7 |
| 13 | 15.757 | 5.4 | air |  |
| 14 | 175.974 | 2.1 | 1.72 / 50.2 | element 8 |
| 15 | -41.107 | 3 | air |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 77.6 | mm | 0.31 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts it immediately in front of the second lens unit. It does not say at what
  distance, so surface 7 next to it is used.
- Stop: the last plane surface is a fixed stop.
