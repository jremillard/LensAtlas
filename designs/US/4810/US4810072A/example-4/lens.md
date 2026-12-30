# Zoom lens, 11 elements, 29 to 67.8 mm, f/3.6 to 4.6

- lens: US4810072A/example-4
- source: US4810072A
- example: Example 4, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 67.8
- f_number: 3.6 to 4.6
- half_field_deg: 36.7 to 17.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 11 elements with spherical
surfaces only. The focal length is 29 to 67.8 mm at f/3.6 to 4.6, with a half field of 36.7 to 17.7
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d18 | d19 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 29 | 3.6 | 36.7 | 29.389 | 0.202 | 1.8 | 36.588104 |
| 2 | 48.4 | not given | not given | 9.38 | 6.186 | 10.1 | 36.599208 |
| 3 | 67.8 | 4.6 | 17.7 | 0.821 | 12.17 | 18.4 | 36.617111 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.1 | 1.8 | 1.79952 / 42.2 | element 1 |
| 2 | 18.5 | 7 | air |  |
| 3 | 11191.64 | 1.45 | 1.7725 / 49.6 | element 2 |
| 4 | 51.76 | 2.2 | air |  |
| 5 | 30.63 | 3.2 | 1.80518 / 25.4 | element 3 |
| 6 | 80.73 | d6 | air |  |
| 7 | 28.04 | 3.4 | 1.6516 / 58.6 | element 4 |
| 8 | 989.54 | 1.55 | air |  |
| 9 | infinity | 0.45 | air | stop |
| 10 | 29.67 | 2.8 | 1.60311 / 60.7 | element 5 |
| 11 | 47.51 | 0.12 | air |  |
| 12 | 17.76 | 2.8 | 1.60311 / 60.7 | element 6 |
| 13 | 44.09 | 1.62 | air |  |
| 14 | -891.52 | 1.3 | 1.84666 / 23.9 | element 7 |
| 15 | 23 | 1.48 | 1.834 / 37.2 | element 8 |
| 16 | 15 | 2.16 | air |  |
| 17 | 70.04 | 2.6 | 1.72342 / 38 | element 9 |
| 18 | -39.48 | d18 | air |  |
| 19 | infinity | d19 | air |  |
| 20 | -61.96 | 1.2 | 1.7859 / 44.2 | element 10 |
| 21 | 1065.77 | 4 | 1.54814 / 45.8 | element 11 |
| 22 | -46.61 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 48.4 | mm | 0.194 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 67.8 | mm | 0.271 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
