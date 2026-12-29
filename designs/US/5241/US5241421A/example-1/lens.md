# Zoom lens, 12 elements, 103 to 290.02 mm, f/4.6 to 5.7

- lens: US5241421A/example-1
- source: US5241421A
- example: Example 1, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 103 to 290.02
- f_number: 4.6 to 5.7
- half_field_deg: 11.9 to 4.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 12 elements with spherical
surfaces only. The focal length is 103 to 290.02 mm at f/4.6 to 5.7, with a half field of 11.9 to
4.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 10.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d9 | d14 | d17 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 103 | 4.6 | 11.9 | 7.58 | 25.7 | 3.62 | 26.58 | 42.233276 |
| 2 | 162.45 | not given | not given | 30.12 | 14.31 | 15.01 | 18.43 | 50.403691 |
| 3 | 290.02 | 5.7 | 4.3 | 53.58 | 3.43 | 25.89 | 1.58 | 67.267318 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 151.419 | 2.7 | 1.80518 / 25.4 | element 1 |
| 2 | 85.522 | 7.2 | 1.48749 / 70.2 | element 2 |
| 3 | -219.368 | 0.2 | air |  |
| 4 | 61.836 | 4.8 | 1.48749 / 70.2 | element 3 |
| 5 | 167.012 | d5 | air |  |
| 6 | -85.347 | 1.4 | 1.83481 / 42.7 | element 4 |
| 7 | 29.329 | 2.42 | air |  |
| 8 | 35.612 | 3.6 | 1.78472 / 25.7 | element 5 |
| 9 | 2177.654 | d9 | air |  |
| 10 | infinity | 8.5 | air | stop |
| 11 | -252.784 | 1.6 | 1.84666 / 23.9 | element 6 |
| 12 | 87.928 | 2.6 | air |  |
| 13 | 96.615 | 5.3 | 1.61772 / 49.8 | element 7 |
| 14 | -37.882 | d14 | air |  |
| 15 | 39.984 | 6.5 | 1.48749 / 70.2 | element 8 |
| 16 | -38.235 | 1.4 | 1.834 / 37.2 | element 9 |
| 17 | -92.14 | d17 | air |  |
| 18 | -514.962 | 1.2 | 1.83481 / 42.7 | element 10 |
| 19 | 53.917 | 1.3 | air |  |
| 20 | -148.709 | 1.1 | 1.83481 / 42.7 | element 11 |
| 21 | 22.894 | 3.2 | 1.76182 / 26.5 | element 12 |
| 22 | 384.995 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 103 | mm | 0.412 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 162.45 | mm | 0.65 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 290.02 | mm | 1.16 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
