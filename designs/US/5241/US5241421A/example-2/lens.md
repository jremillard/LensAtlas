# Zoom lens, 12 elements, 102.5 to 292.04 mm, f/4.6 to 5.7

- lens: US5241421A/example-2
- source: US5241421A
- example: Example 2, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 102.5 to 292.04
- f_number: 4.6 to 5.7
- half_field_deg: 11.9 to 4.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 12 elements with spherical
surfaces only. The focal length is 102.5 to 292.04 mm at f/4.6 to 5.7, with a half field of 11.9 to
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
| 1 | 102.5 | 4.6 | 11.9 | 8.26 | 28.24 | 3.1 | 27.03 | 42.173831 |
| 2 | 162.54 | not given | not given | 31.98 | 16.14 | 14.02 | 18.86 | 50.329369 |
| 3 | 292.04 | 5.7 | 4.2 | 56.66 | 6.44 | 22.49 | 1.98 | 67.230243 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 156.793 | 2.6 | 1.80518 / 25.4 | element 1 |
| 2 | 88.242 | 7.2 | 1.48749 / 70.2 | element 2 |
| 3 | -210.753 | 0.2 | air |  |
| 4 | 63.077 | 4.8 | 1.48749 / 70.2 | element 3 |
| 5 | 166.86 | d5 | air |  |
| 6 | -92.826 | 1.4 | 1.83481 / 42.7 | element 4 |
| 7 | 29.604 | 2.4 | air |  |
| 8 | 35.14 | 3.8 | 1.78472 / 25.7 | element 5 |
| 9 | 859.732 | d9 | air |  |
| 10 | infinity | 8.5 | air | stop |
| 11 | -179.282 | 1.8 | 1.84666 / 23.9 | element 6 |
| 12 | 89.259 | 2.5 | air |  |
| 13 | 105.962 | 5.3 | 1.62374 / 47.1 | element 7 |
| 14 | -37.805 | d14 | air |  |
| 15 | 38.427 | 6.5 | 1.48749 / 70.2 | element 8 |
| 16 | -38.48 | 1.4 | 1.834 / 37.2 | element 9 |
| 17 | -89.953 | d17 | air |  |
| 18 | -534.328 | 1.2 | 1.83481 / 42.7 | element 10 |
| 19 | 50.749 | 1.3 | air |  |
| 20 | -231.829 | 1.1 | 1.83481 / 42.7 | element 11 |
| 21 | 22.982 | 3.2 | 1.76182 / 26.5 | element 12 |
| 22 | 384.995 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 102.5 | mm | 0.41 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 162.54 | mm | 0.65 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 292.04 | mm | 1.17 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
