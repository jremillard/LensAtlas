# Zoom lens, 9 elements, 1 to 2.7 mm, f/3.5 to 4.5

- lens: US4190323A/example-2
- source: US4190323A
- example: Example 2, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2.7
- f_number: 3.5 to 4.5
- half_field_deg: 38.4 to 15.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Wide angle zoom lens with high
zoom ratio". It has 9 elements with spherical surfaces only. The focal length is 1 to 2.7 mm at
f/3.5 to 4.5, with a half field of 38.4 to 15.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: behind surface 8, at the distance s8 in the table, as printed in the patent.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | s8 | d18 |
|---|---|---|---|---|---|---|
| 1 | 1 | 3.5 | 38.4 | 1.7942 | 1.7494 | 1.524538 |
| 2 | 1.81 | not given | not given | 0.6054 | 0.5606 | 2.181339 |
| 3 | 2.7 | 4.5 | 15.5 | 0.1215 | 0.0767 | 2.903197 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.9262 | 0.1021 | 1.618 / 63.4 | element 1 |
| 2 | -9.4751 | 0.0035 | air |  |
| 3 | 3.9261 | 0.0417 | 1.83481 / 42.7 | element 2 |
| 4 | 0.8307 | 0.299 | air |  |
| 5 | -14.8346 | 0.0486 | 1.6968 / 55.5 | element 3 |
| 6 | 2.4413 | 0.1038 | air |  |
| 7 | 1.4396 | 0.1483 | 1.7618 / 27.1 | element 4 |
| 8 | 6.4718 | d8 | air |  |
| 9 | 2.8732 | 0.0962 | 1.72916 / 54.7 | element 5 |
| 10 | -6.2235 | 0.0035 | air |  |
| 11 | 1.2366 | 0.117 | 1.51633 / 64.1 | element 6 |
| 12 | 8.4407 | 0.0035 | air |  |
| 13 | 0.6543 | 0.117 | 1.51118 / 51 | element 7 |
| 14 | 1.1566 | 0.1014 | air |  |
| 15 | 4.0161 | 0.1816 | 1.84666 / 23.9 | element 8 |
| 16 | 0.6109 | 0.15 | air |  |
| 17 | 5.9169 | 0.0917 | 1.60342 / 38 | element 9 |
| 18 | -1.4876 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.5 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 1.81 | mm | 0.00724 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 2.7 | mm | 0.05 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- A second, fixed diaphragm behind the last surface.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
