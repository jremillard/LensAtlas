# Zoom lens, 12 elements, 103.02 to 290 mm, f/4.6 to 5.7

- lens: US5347399A/example-8
- source: US5347399A
- example: Example 8, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 103.02 to 290
- f_number: 4.6 to 5.7
- half_field_deg: 11.9 to 4.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 12
elements with spherical surfaces only. The focal length is 103.02 to 290 mm at f/4.6 to 5.7, with a
half field of 11.9 to 4.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d22 |
|---|---|---|---|---|---|---|
| 1 | 103.02 | 4.6 | 11.9 | 4.08 | 42.45 | 46.958514 |
| 2 | 180 | 4.9 | 6.7 | 19.88 | 22.11 | 51.490239 |
| 3 | 290 | 5.7 | 4.2 | 25.88 | 1.49 | 66.138248 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 95.277 | 6.03 | 1.58913 / 61.2 | element 1 |
| 2 | -775.105 | 0.2 | air |  |
| 3 | 116.45 | 7.73 | 1.497 / 81.6 | element 2 |
| 4 | -116.45 | 0.75 | air |  |
| 5 | -117.694 | 2.64 | 1.84666 / 23.9 | element 3 |
| 6 | -412.588 | d6 | air |  |
| 7 | 453 | 5.1 | 1.80518 / 25.4 | element 4 |
| 8 | -44.85 | 1.5 | 1.6968 / 55.5 | element 5 |
| 9 | 51.555 | 4.5 | air |  |
| 10 | -48.28 | 1.5 | 1.7725 / 49.6 | element 6 |
| 11 | 237.774 | d11 | air |  |
| 12 | 99.383 | 3.78 | 1.618 / 63.4 | element 7 |
| 13 | -135.348 | 0.2 | air |  |
| 14 | 40.801 | 6.73 | 1.497 / 81.6 | element 8 |
| 15 | -71.34 | 0.65 | air |  |
| 16 | -69.208 | 1.54 | 1.80518 / 25.4 | element 9 |
| 17 | -1037.058 | 49.14 | air |  |
| 18 | 47.73 | 3.17 | 1.51742 / 52.4 | element 10 |
| 19 | -2275 | 1.8 | air |  |
| 20 | -34.106 | 1.5 | 1.8061 / 40.9 | element 11 |
| 21 | 34.106 | 4.74 | 1.78472 / 25.7 | element 12 |
| 22 | -211.464 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 103.02 | mm | 0.412 | printed | lens table of Example 8 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 46.97 | mm | 0.188 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 180 | mm | 0.72 | printed | lens table of Example 8 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 51.52 | mm | 0.206 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 290 | mm | 1.16 | printed | lens table of Example 8 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 66.13 | mm | 0.265 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
