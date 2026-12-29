# Zoom lens, 18 elements, 254 to 980 mm, f/10

- lens: US4345822A/example-1
- source: US4345822A
- example: Example 1, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 254 to 980
- f_number: 10
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Telephoto zoom lens". It has 18
elements with spherical surfaces only. The focal length is 254 to 980 mm at f/10. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d14 | d22 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 254 | 10 | not given | 1.83 | 215.34 | 21.06 | 200.04923 |
| 2 | 640 | 10 | not given | 134.31 | 65.08 | 38.85 | 199.998942 |
| 3 | 980 | 10 | not given | 232.82 | 0.79 | 4.62 | 200.028372 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 500 | 7.09 | 1.497 / 81.3 | element 1 |
| 2 | -646.382 | 0.22 | air |  |
| 3 | 322.505 | 8.09 | 1.497 / 81.3 | element 2 |
| 4 | -696.315 | 1.75 | air |  |
| 5 | -680.5 | 4.28 | 1.744 / 44.7 | element 3 |
| 6 | 360 | 5.81 | 1.56873 / 63.2 | element 4 |
| 7 | 1966.422 | d7 | air |  |
| 8 | 605.547 | 2.65 | 1.497 / 81.3 | element 5 |
| 9 | 174.75 | 3.55 | air |  |
| 10 | -189 | 2.8 | 1.618 / 63.4 | element 6 |
| 11 | infinity | 2.39 | air |  |
| 12 | -237.849 | 3.68 | 1.74077 / 27.8 | element 7 |
| 13 | -99.34 | 3 | 1.51821 / 65 | element 8 |
| 14 | 957.523 | d14 | air |  |
| 15 | 816.5 | 4.91 | 1.497 / 81.3 | element 9 |
| 16 | -172.273 | 0.1 | air |  |
| 17 | 270.359 | 7.09 | 1.618 / 63.4 | element 10 |
| 18 | -105.738 | 3.36 | 1.64769 / 33.8 | element 11 |
| 19 | -755.188 | 0.1 | air |  |
| 20 | 144.78 | 3.68 | 1.6968 / 55.5 | element 12 |
| 21 | 445.92 | 2.64 | 1.74077 / 27.8 | element 13 |
| 22 | 200 | d22 | air |  |
| 23 | -288.35 | 2.01 | 1.7725 / 49.6 | element 14 |
| 24 | 143.66 | 0.1 | air |  |
| 25 | 101 | 4.1 | 1.5927 / 35.3 | element 15 |
| 26 | 868 | 70.28 | air |  |
| 27 | 814.439 | 3.57 | 1.80518 / 25.4 | element 16 |
| 28 | infinity | 43.07 | air |  |
| 29 | 79.199 | 2.01 | 1.74077 / 27.8 | element 17 |
| 30 | 122.016 | 2.17 | 1.83481 / 42.7 | element 18 |
| 31 | 58.575 | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 254 | mm | 1.02 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 640 | mm | 2.56 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 980 | mm | 3.92 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
