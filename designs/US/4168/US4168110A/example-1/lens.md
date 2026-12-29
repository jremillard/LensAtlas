# Zoom lens, 10 elements, 100 to 195 mm, f/4.5

- lens: US4168110A/example-1
- source: US4168110A
- example: Example 1, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 195
- f_number: 4.5
- half_field_deg: 24.1 to 12.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens having small
distortion". It has 10 elements with spherical surfaces only. The focal length is 100 to 195 mm at
f/4.5, with a half field of 24.1 to 12.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 8.29 behind surface 12, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d20 |
|---|---|---|---|---|---|
| 1 | 100 | 4.5 | 24.1 | 78.43 | 87.499577 |
| 2 | 150 | 4.5 | not given | 25.06 | 115.645262 |
| 3 | 195 | 4.5 | 12.6 | 0.43 | 140.97569 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 156.344 | 4.27 | 1.834 / 37.2 | element 1 |
| 2 | 56.516 | 14.27 | air |  |
| 3 | -393.706 | 3.05 | 1.50048 / 65.9 | element 2 |
| 4 | 390.567 | 1.78 | air |  |
| 5 | 78.629 | 7.56 | 1.80518 / 25.4 | element 3 |
| 6 | 164.075 | d6 | air |  |
| 7 | 72.444 | 6.95 | 1.67 / 57.4 | element 4 |
| 8 | 1026.876 | 0.12 | air |  |
| 9 | 42.68 | 10.84 | 1.7725 / 49.6 | element 5 |
| 10 | 96.602 | 3.95 | air |  |
| 11 | 196.755 | 6.15 | 1.80518 / 25.4 | element 6 |
| 12 | 31.451 | 9.51 | air |  |
| 13 | 55.109 | 6.3 | 1.6172 / 54 | element 7 |
| 14 | 307.171 | 7.67 | air |  |
| 15 | -36212.899 | 5.24 | 1.59551 / 39.2 | element 8 |
| 16 | -46.988 | 1.91 | air |  |
| 17 | -44.294 | 2.44 | 1.6968 / 55.5 | element 9 |
| 18 | 43.651 | 1.44 | air |  |
| 19 | 50.073 | 5.49 | 1.62041 / 60.3 | element 10 |
| 20 | -170.978 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.5 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 150 | mm | 0.6 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 195 | mm | 0.78 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- A second, fixed diaphragm behind the last surface that moves with the zoom.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
