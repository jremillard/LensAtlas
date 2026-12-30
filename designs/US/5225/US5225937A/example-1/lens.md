# Zoom lens, 14 elements, 1 to 7.5 mm, f/2.07 to 2.7

- lens: US5225937A/example-1
- source: US5225937A
- example: Example 1 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 7.5
- f_number: 2.07 to 2.7
- half_field_deg: 25.45 to 3.65
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 14 elements with spherical
surfaces only. The focal length is 1 to 7.5 mm at f/2.07 to 2.7, with a half field of 25.45 to 3.65
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.07 | 25.45 | 0.11 | 2.28 | 0.18 | 0.6582477 |
| 2 | 2.4 | not given | not given | 1.29 | 0.72 | 0.56 | 0.6647583 |
| 3 | 7.5 | 2.7 | 3.65 | 2.11 | 0.34 | 0.12 | 0.655057 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.293 | 0.1585 | 1.80518 / 25.4 | element 1 |
| 2 | 3.212 | 0.7017 | 1.51633 / 64.1 | element 2 |
| 3 | -7.244 | 0.0226 | air |  |
| 4 | 2.643 | 0.3735 | 1.6968 / 55.5 | element 3 |
| 5 | 8.515 | d5 | air |  |
| 6 | 5.457 | 0.0792 | 1.7725 / 49.6 | element 4 |
| 7 | 1.046 | 0.3327 | air |  |
| 8 | -1.254 | 0.0792 | 1.6968 / 55.5 | element 5 |
| 9 | 1.255 | 0.2943 | 1.84666 / 23.9 | element 6 |
| 10 | 21.076 | d10 | air |  |
| 11 | -2.415 | 0.0905 | 1.6968 / 55.5 | element 7 |
| 12 | -16.551 | d12 | air |  |
| 13 | 6.146 | 0.3282 | 1.65844 / 50.9 | element 8 |
| 14 | -2.31 | 0.1698 | air |  |
| 15 | infinity | 0.2264 | air | stop |
| 16 | 3.354 | 0.3169 | 1.62374 / 47.1 | element 9 |
| 17 | -4.677 | 0.0949 | air |  |
| 18 | -2.126 | 0.1019 | 1.84666 / 23.9 | element 10 |
| 19 | -41.309 | 0.017 | air |  |
| 20 | 2.57 | 0.2943 | 1.63854 / 55.4 | element 11 |
| 21 | -7.703 | 1.5181 | air |  |
| 22 | 102.17 | 0.0792 | 1.834 / 37.2 | element 12 |
| 23 | 1.346 | 0.0865 | air |  |
| 24 | 4.212 | 0.2151 | 1.51633 / 64.1 | element 13 |
| 25 | -2.881 | 0.017 | air |  |
| 26 | 1.362 | 0.2943 | 1.57099 / 50.8 | element 14 |
| 27 | -154.621 | 0.5659 | air |  |
| 28 | infinity | 0.6791 | 1.51633 / 64.1 | filter or cover plate |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 2.4 | mm | 0.0096 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 7.5 | mm | 0.03 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The spaces are printed with two decimals for a focal length of 1. The calculated focal lengths
  differ from the printed ones by up to 0.8 % for that reason.
- Misprint corrected: the space behind surface 11 is 0.0905, the patent text has 0.905. With the
  printed number all focal lengths come out a fourth too short.
- The text prints the second thickness as "2 = 0.7017" instead of "D2 = 0.7017".
- The table was read by an AI from the text of the patent and traced before it was taken.
