# Zoom lens, 7 elements, 36 to 77.6 mm

- lens: US5539581A/example-6
- source: US5539581A
- example: Example 6, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 77.6
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corp. from the patent "Zoom lens system". It has 7 elements with spherical
surfaces only. The focal length is 36 to 77.6 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d16 |
|---|---|---|---|---|---|
| 1 | 36 | not given | not given | 24.3228 | 42.9869 |
| 2 | 50 | not given | not given | 12.0723 | 53.875 |
| 3 | 77.6 | not given | not given | 0.8687 | 75.3392 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.349 | 1.6 | 1.84042 / 43.3 | element 1 |
| 2 | 18.462 | 6 | air |  |
| 3 | -225.999 | 1.5 | 1.79631 / 40.9 | element 2 |
| 4 | 52.055 | 1.3 | air |  |
| 5 | 31.34 | 3.8 | 1.79504 / 28.6 | element 3 |
| 6 | 264.001 | d6 | air |  |
| 7 | infinity | 0 | air | stop |
| 8 | 24.089 | 3.3 | 1.6228 / 57 | element 4 |
| 9 | -91.328 | 1.1 | air |  |
| 10 | 18.442 | 3.8 | 1.58913 / 61 | element 5 |
| 11 | 136.206 | 0.7 | air |  |
| 12 | -77.482 | 4.2 | 1.80384 / 33.9 | element 6 |
| 13 | 14.876 | 3.8 | air |  |
| 14 | 362.115 | 2 | 1.51823 / 59 | element 7 |
| 15 | -26.778 | 3 | air |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 77.6 | mm | 0.31 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
