# Zoom lens, 12 elements, 1 to 7.6 mm, f/1.6 to 2.7

- lens: US5612825A/example-8
- source: US5612825A
- example: Example 8, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 7.6
- f_number: 1.6 to 2.7
- half_field_deg: 26.2 to 3.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 12 elements with spherical
surfaces only. The focal length is 1 to 7.6 mm at f/1.6 to 2.7, with a half field of 26.2 to 3.7
degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d17 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.6 | 26.2 | 0.14 | 2.35 | 0.92 | 0.621594 |
| 2 | 2.82 | not given | not given | 1.42 | 1.07 | 0.35 | 1.191822 |
| 3 | 7.6 | 2.7 | 3.7 | 2.27 | 0.22 | 0.92 | 0.633085 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.8611 | 0.1692 | 1.80518 / 25.4 | element 1 |
| 2 | 3.2097 | 0.7692 | 1.51633 / 64.1 | element 2 |
| 3 | -11.0028 | 0.0308 | air |  |
| 4 | 2.5538 | 0.4308 | 1.62299 / 58.1 | element 3 |
| 5 | 7.3232 | d5 | air |  |
| 6 | 4.0056 | 0.1077 | 1.66672 / 48.3 | element 4 |
| 7 | 0.9276 | 0.5221 | air |  |
| 8 | -1.2549 | 0.1077 | 1.6968 / 55.5 | element 5 |
| 9 | 1.2472 | 0.3077 | 1.84666 / 23.9 | element 6 |
| 10 | 41.2629 | d10 | air |  |
| 11 | infinity | 0.18 | air | stop |
| 12 | 6.8217 | 0.2923 | 1.58313 / 59.4 | element 7 |
| 13 | -4.5509 | 0.0231 | air |  |
| 14 | 2.3838 | 0.4154 | 1.51633 / 64.1 | element 8 |
| 15 | -5.3625 | 0.0665 | air |  |
| 16 | -3.1734 | 0.1077 | 1.80518 / 25.4 | element 9 |
| 17 | -9.9678 | d17 | air |  |
| 18 | 4.8954 | 0.1077 | 1.84666 / 23.9 | element 10 |
| 19 | 1.8346 | 0.0562 | air |  |
| 20 | 2.3837 | 0.3385 | 1.65844 / 50.9 | element 11 |
| 21 | -4.5052 | 0.0231 | air |  |
| 22 | 2.7343 | 0.2308 | 1.51633 / 64.1 | element 12 |
| 23 | 14.0812 | 0.7692 | air |  |
| 24 | infinity | 0.9231 | 1.51633 / 64.1 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 2.82 | mm | 0.0113 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 7.6 | mm | 0.051 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
