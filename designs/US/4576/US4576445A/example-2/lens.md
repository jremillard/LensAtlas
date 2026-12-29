# Zoom lens, 17 elements, 36 to 101.999 mm, f/3.34 to 4.62

- lens: US4576445A/example-2
- source: US4576445A
- example: Example 2, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 101.999
- f_number: 3.34 to 4.62
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nippon Kogaku K. K. from the patent "Zoom lens". It has 17 elements with spherical
surfaces only. The focal length is 36 to 101.999 mm at f/3.34 to 4.62. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d15 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 36 | 3.34 | not given | 0.346 | 15.249 | 7.529 | 47.560631 |
| 2 | 60.596 | not given | not given | 9.59 | 8.507 | 5.026 | 56.805879 |
| 3 | 101.999 | 4.62 | not given | 17.901 | 3.822 | 1.401 | 65.114475 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 96.162 | 1.1 | 1.86074 / 23 | element 1 |
| 2 | 48.6 | 5.8 | 1.6228 / 57 | element 2 |
| 3 | 791.454 | 0.2 | air |  |
| 4 | 38.5 | 5.2 | 1.62041 / 60.3 | element 3 |
| 5 | 201.163 | d5 | air |  |
| 6 | 145 | 0.9 | 1.84042 / 43.3 | element 4 |
| 7 | 17.132 | 4.3 | air |  |
| 8 | -293.874 | 3.2 | 1.80518 / 25.4 | element 5 |
| 9 | -24.2 | 0.9 | 1.78797 / 47.5 | element 6 |
| 10 | 93.157 | 1.3 | air |  |
| 11 | 26 | 1.7 | 1.80518 / 25.4 | element 7 |
| 12 | 34.047 | d12 | air |  |
| 13 | -19.458 | 1 | 1.6968 / 55.6 | element 8 |
| 14 | 29.43 | 3.8 | 1.79631 / 41 | element 9 |
| 15 | -45.453 | d15 | air |  |
| 16 | 82.943 | 3 | 1.62041 / 60.3 | element 10 |
| 17 | -70.737 | 0.2 | air |  |
| 18 | 69.486 | 5.5 | 1.62299 / 58.2 | element 11 |
| 19 | -23.703 | 0.9 | 1.79504 / 28.6 | element 12 |
| 20 | -77.225 | 0.2 | air |  |
| 21 | 36.035 | 5.2 | 1.62041 / 60.3 | element 13 |
| 22 | -466.547 | 6.4 | air |  |
| 23 | -159 | 4 | 1.87739 / 38.1 | element 14 |
| 24 | 26.496 | 2.4 | air |  |
| 25 | 156.352 | 2.5 | 1.5168 / 64.1 | element 15 |
| 26 | -42.344 | 0.2 | air |  |
| 27 | 40.144 | 5.9 | 1.54814 / 45.9 | element 16 |
| 28 | -20.693 | 1 | 1.79668 / 45.5 | element 17 |
| 29 | -181.842 | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.5 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 47.562 | mm | 0.19 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 60.596 | mm | 0.242 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 56.805 | mm | 0.227 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 101.999 | mm | 0.408 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 65.116 | mm | 0.26 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says only that it moves together with the third lens group.
- Field: the text gives a largest full angle of about 60 degrees for this kind of lens.
