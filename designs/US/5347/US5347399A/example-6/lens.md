# Zoom lens, 13 elements, 103 to 290 mm, f/4.7 to 6.1

- lens: US5347399A/example-6
- source: US5347399A
- example: Example 6, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 103 to 290
- f_number: 4.7 to 6.1
- half_field_deg: 11.8 to 4.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 13
elements with spherical surfaces only. The focal length is 103 to 290 mm at f/4.7 to 6.1, with a
half field of 11.8 to 4.2 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d20 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 103 | 4.7 | 11.8 | 2.7 | 38.34 | 5 | 43.666041 |
| 2 | 180 | 5.1 | 6.7 | 15.16 | 20.77 | 10.11 | 43.659856 |
| 3 | 290 | 6.1 | 4.2 | 20.25 | 2.69 | 23.09 | 43.660054 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 79.586 | 6.78 | 1.58913 / 61.2 | element 1 |
| 2 | -205.014 | 0.18 | air |  |
| 3 | 79.993 | 7.25 | 1.48749 / 70.2 | element 2 |
| 4 | -139.853 | 2.25 | 1.80518 / 25.4 | element 3 |
| 5 | 349.129 | d5 | air |  |
| 6 | 272.731 | 6.18 | 1.80518 / 25.4 | element 4 |
| 7 | -40.649 | 1.35 | 1.6968 / 55.5 | element 5 |
| 8 | 40.649 | 4.18 | air |  |
| 9 | -40.649 | 1.35 | 1.7725 / 49.6 | element 6 |
| 10 | 208.603 | d10 | air |  |
| 11 | 61.032 | 4.1 | 1.62299 / 58.1 | element 7 |
| 12 | -109.079 | 0.18 | air |  |
| 13 | 36.634 | 5.36 | 1.48749 / 70.2 | element 8 |
| 14 | -71.424 | 1.35 | 1.80518 / 25.4 | element 9 |
| 15 | 233.914 | 41.9 | air |  |
| 16 | 39.419 | 2.87 | 1.51742 / 52.4 | element 10 |
| 17 | 775.356 | 1.68 | air |  |
| 18 | -31.075 | 1.35 | 1.7725 / 49.6 | element 11 |
| 19 | 31.075 | 4.33 | 1.68893 / 31.1 | element 12 |
| 20 | -117.014 | d20 | air |  |
| 21 | -70 | 1.5 | 1.51633 / 64.1 | element 13 |
| 22 | -104.027 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 103 | mm | 0.412 | printed | lens table of Example 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 43.66 | mm | 0.175 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 180 | mm | 0.72 | printed | lens table of Example 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 43.66 | mm | 0.175 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 290 | mm | 1.16 | printed | lens table of Example 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 43.66 | mm | 0.175 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
