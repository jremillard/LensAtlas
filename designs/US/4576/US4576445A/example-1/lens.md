# Zoom lens, 17 elements, 36 to 101.999 mm, f/3.36 to 4.6

- lens: US4576445A/example-1
- source: US4576445A
- example: Example 1, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 101.999
- f_number: 3.36 to 4.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nippon Kogaku K. K. from the patent "Zoom lens". It has 17 elements with spherical
surfaces only. The focal length is 36 to 101.999 mm at f/3.36 to 4.6. The table gives 3 positions.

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
| 1 | 36 | 3.36 | not given | 0.378 | 15.236 | 7.566 | 46.929804 |
| 2 | 60.596 | not given | not given | 9.622 | 8.495 | 5.063 | 56.17482 |
| 3 | 101.999 | 4.6 | not given | 17.933 | 3.81 | 1.438 | 64.483925 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 95.772 | 1.1 | 1.86074 / 23 | element 1 |
| 2 | 49 | 5.9 | 1.56384 / 60.8 | element 2 |
| 3 | -8000 | 0.2 | air |  |
| 4 | 37.46 | 5.2 | 1.61025 / 56.7 | element 3 |
| 5 | 202.222 | d5 | air |  |
| 6 | 162 | 0.9 | 1.79631 / 41 | element 4 |
| 7 | 17.08 | 4.3 | air |  |
| 8 | -800 | 3.5 | 1.7847 / 26.1 | element 5 |
| 9 | -23 | 0.9 | 1.78797 / 47.5 | element 6 |
| 10 | 67.5 | 1.2 | air |  |
| 11 | 27.5 | 1.6 | 1.7847 / 26.1 | element 7 |
| 12 | 39.227 | d12 | air |  |
| 13 | -19.85 | 1 | 1.6968 / 55.6 | element 8 |
| 14 | 28.96 | 3.8 | 1.79631 / 41 | element 9 |
| 15 | -47.254 | d15 | air |  |
| 16 | 84.552 | 3 | 1.62041 / 60.4 | element 10 |
| 17 | -69.613 | 0.2 | air |  |
| 18 | 68.528 | 5.5 | 1.60729 / 59.6 | element 11 |
| 19 | -23.93 | 0.9 | 1.79504 / 28.6 | element 12 |
| 20 | -72.251 | 0.2 | air |  |
| 21 | 36.118 | 5.1 | 1.62041 / 60.4 | element 13 |
| 22 | -434.489 | 6.3 | air |  |
| 23 | -138 | 4.8 | 1.79631 / 41 | element 14 |
| 24 | 25.051 | 2.4 | air |  |
| 25 | 191.183 | 2.5 | 1.4645 / 65.8 | element 15 |
| 26 | -41.895 | 0.2 | air |  |
| 27 | 37.5 | 5.9 | 1.51118 / 50.9 | element 16 |
| 28 | -21.535 | 1 | 1.79668 / 45.5 | element 17 |
| 29 | -118.497 | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.5 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 46.929 | mm | 0.188 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 60.596 | mm | 0.242 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 56.173 | mm | 0.225 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 101.999 | mm | 0.408 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 64.483 | mm | 0.258 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says only that it moves together with the third lens group.
- Field: the text gives a largest full angle of about 60 degrees for this kind of lens.
