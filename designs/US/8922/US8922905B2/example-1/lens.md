# Zoom projection lens, 18 elements, 10 to 20.1 mm

- lens: US8922905B2/example-1
- source: US8922905B2
- example: Example 1, in text.md
- type: zoom projection lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10 to 20.1
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by FUJIFILM Corporation from the patent "Variable-magnification projection
optical system and projection display device". It has 18 elements with spherical surfaces only. The
focal length is 10 to 20.1 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 25 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d14 | d18 | d20 | d40 |
|---|---|---|---|---|---|---|---|---|
| 1 | 10 | not given | not given | 2.2567 | 22.1899 | 1.2207 | 0.4808 | 0.000135 |
| 2 | 15.2 | not given | not given | 7.5679 | 15.734 | 0.439 | 2.4074 | -0.024432 |
| 3 | 20.1 | not given | not given | 10.2696 | 11.5375 | 0.24 | 4.1011 | -0.060404 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 408.7408 | 0.6748 | 1.7552 / 27.51 | element 1 |
| 2 | 22.7534 | 2.8455 | air |  |
| 3 | 27.1751 | 2.3217 | 1.618 / 63.33 | element 2 |
| 4 | infinity | 0.9785 | air |  |
| 5 | 36.9152 | 1.2372 | 1.60311 / 60.64 | element 3 |
| 6 | 82.2389 | 0.1109 | air |  |
| 7 | 43.7245 | 1.9393 | 1.60738 / 56.71 | element 4 |
| 8 | -121.3167 | d8 | air |  |
| 9 | 25.8248 | 1.6067 | 1.62041 / 60.29 | element 5 |
| 10 | 10.6271 | 1.9377 | air |  |
| 11 | -26.2435 | 0.5013 | 1.6516 / 58.55 | element 6 |
| 12 | 11.7689 | 0.58 | air |  |
| 13 | 12.9717 | 1.0058 | 1.80518 / 25.42 | element 7 |
| 14 | 29.6117 | d14 | air |  |
| 15 | 27.8132 | 0.4161 | 1.80518 / 25.42 | element 8 |
| 16 | 16.5256 | 0.6989 | air |  |
| 17 | 52.8765 | 1.1215 | 1.7995 / 42.34 | element 9 |
| 18 | -52.8765 | d18 | air |  |
| 19 | 14.0579 | 2.3796 | 1.497 / 81.61 | element 10 |
| 20 | -29.3559 | d20 | air |  |
| 21 | -69.1558 | 0.3374 | 1.51742 / 52.43 | element 11 |
| 22 | 9.4567 | 0.384 | air |  |
| 23 | 8.8065 | 1.2774 | 1.738 / 32.26 | element 12 |
| 24 | 20.4635 | 0.5093 | air |  |
| 25 | infinity | 9.724 | air | stop |
| 26 | -10.025 | 0.2571 | 1.51742 / 52.43 | element 13 |
| 27 | 11.6643 | 0.5993 | air |  |
| 28 | infinity | 2.6463 | 1.497 / 81.61 | element 14 |
| 29 | -5.5431 | 0.0562 | air |  |
| 30 | -5.4013 | 0.3374 | 1.61772 / 49.81 | element 15 |
| 31 | -18.0578 | 0.0643 | air |  |
| 32 | 55.6278 | 0.3567 | 1.738 / 32.26 | element 16 |
| 33 | 12.8775 | 0.0096 | air |  |
| 34 | 13.0141 | 2.2012 | 1.497 / 81.61 | element 17 |
| 35 | -15.4118 | 0.1735 | air |  |
| 36 | 18.1194 | 2.3661 | 1.497 / 81.61 | element 18 |
| 37 | -13.3639 | 3.5174 | air |  |
| 38 | infinity | 18.7185 | 1.51633 / 64.14 |  |
| 39 | infinity | 0.482 | 1.50847 / 61.19 |  |
| 40 | infinity | d40 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 15.2 | mm | 0.0608 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 20.1 | mm | 0.0804 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
