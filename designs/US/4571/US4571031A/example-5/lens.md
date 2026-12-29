# Zoom lens, 12 elements, 28.7 to 81.264 mm, f/4 to 4.5

- lens: US4571031A/example-5
- source: US4571031A
- example: Example 5, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.7 to 81.264
- f_number: 4 to 4.5
- half_field_deg: 37 to 14.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Wide angle zoom objective". It has 12
elements and one aspheric surface. The focal length is 28.7 to 81.264 mm at f/4 to 4.5, with a half
field of 37 to 14.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 13 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d19 | d25 |
|---|---|---|---|---|---|---|
| 1 | 28.7 | 4 | 37 | 43.407 | 0.612 | 37.187056 |
| 2 | 54.515 | not given | not given | 11.673 | 6.011 | 50.459716 |
| 3 | 81.264 | 4.5 | 14.9 | 0.015 | 11.411 | 63.747723 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.845 | 2.2 | 1.834 / 37.2 | element 1 |
| 2 | 22.683 | 6.39 | air |  |
| 3 | 82.827 | 3 | 1.49171 / 57.4 | element 2, asphere |
| 4 | 82.827 | 1.81 | air |  |
| 5 | -587.732 | 1.5 | 1.834 / 37.2 | element 3 |
| 6 | 40.256 | 2.63 | air |  |
| 7 | 37.865 | 3.5 | 1.84666 / 23.9 | element 4 |
| 8 | 246.554 | d8 | air |  |
| 9 | 40.026 | 3.05 | 1.7725 / 49.6 | element 5 |
| 10 | 135.262 | 0.15 | air |  |
| 11 | 26.75 | 3.42 | 1.713 / 53.8 | element 6 |
| 12 | 80.526 | 2 | air |  |
| 13 | infinity | 0.5 | air | stop |
| 14 | 26.924 | 3.06 | 1.713 / 53.8 | element 7 |
| 15 | 70.067 | 2.27 | air |  |
| 16 | -181.905 | 1.55 | 1.84666 / 23.9 | element 8 |
| 17 | 17.03 | 2.49 | air |  |
| 18 | 62.353 | 2.83 | 1.63636 / 35.4 | element 9 |
| 19 | -35.393 | d19 | air |  |
| 20 | -36.772 | 2.18 | 1.59551 / 39.2 | element 10 |
| 21 | -33.951 | 0.81 | air |  |
| 22 | -97.544 | 2 | 1.8061 / 40.9 | element 11 |
| 23 | 42.127 | 0.67 | air |  |
| 24 | 43.779 | 3 | 1.62004 / 36.3 | element 12 |
| 25 | -97.032 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.0305E-06 | 4.379E-09 | -2.885E-12 | 2.8756E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.7 | mm | 0.115 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 54.515 | mm | 0.218 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 81.264 | mm | 0.325 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
