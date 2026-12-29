# Zoom lens, 8 elements, 36 to 77.6 mm, f/3.9 to 5.9

- lens: US5539581A/example-1
- source: US5539581A
- example: Example 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 77.6
- f_number: 3.9 to 5.9
- half_field_deg: 32.3 to 15.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corp. from the patent "Zoom lens system". It has 8 elements with spherical
surfaces only. The focal length is 36 to 77.6 mm at f/3.9 to 5.9, with a half field of 32.3 to 15.6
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

| position | focal length | F-number | half field (deg) | d6 | d15 |
|---|---|---|---|---|---|
| 1 | 36 | 3.9 | 32.3 | 31.5162 | 46.9186 |
| 2 | 50 | not given | not given | 16.066 | 57.7923 |
| 3 | 77.6 | 5.9 | 15.6 | 1.9355 | 79.2292 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.941 | 1.6 | 1.834 / 37.2 | element 1 |
| 2 | 21.663 | 6 | air |  |
| 3 | -119.939 | 1.5 | 1.834 / 37.2 | element 2 |
| 4 | 71.36 | 2.15 | air |  |
| 5 | 40.732 | 3.7 | 1.80518 / 25.4 | element 3 |
| 6 | -493.366 | d6 | air |  |
| 7 | 48.87 | 2 | 1.72 / 50.3 | element 4 |
| 8 | 422.928 | 0.1 | air |  |
| 9 | 20.803 | 2.7 | 1.51823 / 59 | element 5 |
| 10 | 72.239 | 0.1 | air |  |
| 11 | 19.805 | 6.8 | 1.5168 / 64.1 | element 6 |
| 12 | -121.457 | 1.7 | 1.8061 / 33.3 | element 7 |
| 13 | 13.733 | 6.25 | air |  |
| 14 | 101.398 | 2.2 | 1.58913 / 61.2 | element 8 |
| 15 | -51.511 | d15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 77.6 | mm | 0.31 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts it immediately in front of the second lens unit. It does not say at what
  distance, so surface 7 next to it is used.
