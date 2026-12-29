# Zoom lens, 12 elements, 103 to 290.11 mm, f/4.6 to 5.7

- lens: US5241421A/example-10
- source: US5241421A
- example: Example 10, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 103 to 290.11
- f_number: 4.6 to 5.7
- half_field_deg: 11.85 to 4.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 12 elements with spherical
surfaces only. The focal length is 103 to 290.11 mm at f/4.6 to 5.7, with a half field of 11.85 to
4.2 degrees. The table gives 3 positions.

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
| 1 | 103 | 4.6 | 11.85 | 3.27 | 20.44 | 2.55 | 26.14 | 40.902487 |
| 2 | 163.62 | not given | not given | 28.28 | 9.68 | 13.32 | 17.42 | 49.616141 |
| 3 | 290.11 | 5.7 | 4.2 | 54.31 | 2.52 | 20.47 | 1.14 | 65.951196 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 114.286 | 2 | 1.80518 / 25.4 | element 1 |
| 2 | 72.562 | 7.6 | 1.48749 / 70.2 | element 2 |
| 3 | -207.072 | 0.2 | air |  |
| 4 | 56.591 | 4 | 1.48749 / 70.2 | element 3 |
| 5 | 105 | d5 | air |  |
| 6 | -61.005 | 1.3 | 1.804 / 46.6 | element 4 |
| 7 | 31.734 | 2.85 | air |  |
| 8 | 39.83 | 3.7 | 1.72825 / 28.5 | element 5 |
| 9 | -161.753 | d9 | air |  |
| 10 | infinity | 5 | air | stop |
| 11 | -2008.834 | 1.6 | 1.84666 / 23.9 | element 6 |
| 12 | 80.15 | 2.6 | air |  |
| 13 | 80.211 | 5.5 | 1.52226 / 60.6 | element 7 |
| 14 | -35.893 | d14 | air |  |
| 15 | 44.11 | 6.2 | 1.48749 / 70.2 | element 8 |
| 16 | -32.668 | 1.4 | 1.834 / 37.2 | element 9 |
| 17 | -67.966 | d17 | air |  |
| 18 | -150.229 | 1 | 1.883 / 40.8 | element 10 |
| 19 | 37.471 | 1.3 | air |  |
| 20 | -375.21 | 3 | 1.76182 / 26.5 | element 11 |
| 21 | -21.869 | 1 | 1.7725 / 49.6 | element 12 |
| 22 | -800 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 103 | mm | 0.412 | printed | lens table of Example 10 in text.md |
| f_2 | focal length | position 2 | 163.62 | mm | 0.654 | printed | lens table of Example 10 in text.md |
| f_3 | focal length | position 3 | 290.11 | mm | 1.16 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
