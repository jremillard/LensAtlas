# Zoom lens, 12 elements, 83.8 to 197.3 mm, f/4.5

- lens: US4650291A/example-3
- source: US4650291A
- example: Example 3, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 83.8 to 197.3
- f_number: 4.5
- half_field_deg: 14.45 to 6.25
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 12 elements with spherical
surfaces only. The focal length is 83.8 to 197.3 mm at f/4.5, with a half field of 14.45 to 6.25
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d8 | d20 |
|---|---|---|---|---|---|---|
| 1 | 83.8 | 4.5 | 14.45 | 0.84 | 17.57 | 61.729504 |
| 2 | 146.3 | 4.5 | not given | 42.49 | 10.91 | 61.744098 |
| 3 | 197.3 | 4.5 | 6.25 | 56.92 | 5.48 | 61.742281 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 86.86 | 2.6 | 1.80518 / 25.4 | element 1 |
| 2 | 45 | 9.3 | 1.6393 / 44.9 | element 2 |
| 3 | -363.58 | d3 | air |  |
| 4 | -1712.75 | 1.45 | 1.7725 / 49.6 | element 3 |
| 5 | 60.48 | 2.35 | air |  |
| 6 | -49.1 | 2.5 | 1.7725 / 49.6 | element 4 |
| 7 | 26.12 | 4.1 | 1.84666 / 23.9 | element 5 |
| 8 | 127.76 | d8 | air |  |
| 9 | 349.71 | 2.6 | 1.7725 / 49.6 | element 6 |
| 10 | -60.76 | 0.15 | air |  |
| 11 | 52.73 | 4.8 | 1.735 / 49.8 | element 7 |
| 12 | -37.7 | 1.5 | 1.84666 / 23.9 | element 8 |
| 13 | 1223.59 | 1.6 | air |  |
| 14 | infinity | 26.68 | air | stop |
| 15 | 75.22 | 2.99 | 1.68893 / 31.1 | element 9 |
| 16 | 276.89 | 2.18 | 1.48749 / 70.1 | element 10 |
| 17 | 32.11 | 24.87 | air |  |
| 18 | 106.47 | 5.8 | 1.55671 / 58.7 | element 11 |
| 19 | -50.39 | 2.01 | 1.8061 / 40.9 | element 12 |
| 20 | -141.54 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 83.8 | mm | 0.335 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 146.3 | mm | 0.585 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 197.3 | mm | 0.789 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the patent prints the range of 2ω in the wrong order, the small angle first.
