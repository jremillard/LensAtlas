# Zoom projection lens, 18 elements, 10 to 19 mm

- lens: US8922905B2/example-4
- source: US8922905B2
- example: Example 4, in text.md
- type: zoom projection lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10 to 19
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by FUJIFILM Corporation from the patent "Variable-magnification projection
optical system and projection display device". It has 18 elements with spherical surfaces only. The
focal length is 10 to 19 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 23 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d16 | d18 | d40 |
|---|---|---|---|---|---|---|---|---|
| 1 | 10 | not given | not given | 0.679 | 26.8735 | 0.4017 | 3.3189 | -0.000327 |
| 2 | 15.4 | not given | not given | 9.5006 | 16.4397 | 0.3972 | 4.9357 | -0.027855 |
| 3 | 19 | not given | not given | 13.0978 | 11.3786 | 0.8418 | 5.9551 | -0.053918 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 135.4293 | 0.7182 | 1.62588 / 35.7 | element 1 |
| 2 | 18.3928 | 1.7352 | air |  |
| 3 | 20.0717 | 4.0069 | 1.618 / 63.33 | element 2 |
| 4 | -114.152 | 0.0695 | air |  |
| 5 | 25.02 | 0.954 | 1.713 / 53.87 | element 3 |
| 6 | 30.9814 | d6 | air |  |
| 7 | 30.0024 | 0.5792 | 1.618 / 63.33 | element 4 |
| 8 | 13.9771 | 2.6002 | air |  |
| 9 | -96.687 | 0.8341 | 1.618 / 63.33 | element 5 |
| 10 | 12.5347 | 0.7996 | air |  |
| 11 | 14.0483 | 1.2766 | 1.8061 / 33.27 | element 6 |
| 12 | 27.1163 | d12 | air |  |
| 13 | 123.8157 | 0.7808 | 1.69895 / 30.13 | element 7 |
| 14 | 14.9176 | 0.3224 | air |  |
| 15 | 15.5424 | 1.7744 | 1.48749 / 70.23 | element 8 |
| 16 | -31.7723 | d16 | air |  |
| 17 | 25.1179 | 1.6246 | 1.7432 / 49.34 | element 9 |
| 18 | -31.1848 | d18 | air |  |
| 19 | -28.0919 | 0.4022 | 1.58144 / 40.75 | element 10 |
| 20 | 8.4803 | 0.268 | air |  |
| 21 | 8.1644 | 1.0227 | 1.84666 / 23.78 | element 11 |
| 22 | 26.5805 | 0.0429 | air |  |
| 23 | infinity | 6.3225 | air | stop |
| 24 | 15.0072 | 0.4025 | 1.58144 / 40.75 | element 12 |
| 25 | 9.6507 | 1.2239 | air |  |
| 26 | -7.5339 | 0.3218 | 1.58144 / 40.75 | element 13 |
| 27 | 20.5357 | 0.3757 | air |  |
| 28 | 16.8537 | 2.2914 | 1.497 / 81.61 | element 14 |
| 29 | -6.2892 | 0.0297 | air |  |
| 30 | -6.1928 | 0.4022 | 1.834 / 37.16 | element 15 |
| 31 | 39.2699 | 0.0345 | air |  |
| 32 | 45.5112 | 2.042 | 1.497 / 81.61 | element 16 |
| 33 | -8.8107 | 0.0483 | air |  |
| 34 | -176.2569 | 1.455 | 1.744 / 44.78 | element 17 |
| 35 | -12.7849 | 0.0483 | air |  |
| 36 | 15.8635 | 1.5318 | 1.497 / 81.61 | element 18 |
| 37 | -65.1695 | 3.4202 | air |  |
| 38 | infinity | 18.7445 | 1.51633 / 64.14 |  |
| 39 | infinity | 0.4827 | 1.50847 / 61.19 |  |
| 40 | infinity | d40 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 15.4 | mm | 0.0616 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 19 | mm | 0.076 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 19.0857). The
  patent means something else, or the number was misread.
