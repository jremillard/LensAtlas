# Zoom lens, 12 elements, 50 to 100 mm, f/4 to 6.5

- lens: US5039211A/table-1
- source: US5039211A
- example: Table 1, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 6
- object: infinity
- focal_length_mm: 50 to 100
- f_number: 4 to 6.5
- half_field_deg: 23.8 to 12.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens capable of image blur
compensation". It has 12 elements with spherical surfaces only. The focal length is 50 to 100 mm at
f/4 to 6.5, with a half field of 23.8 to 12.1 degrees. The table gives 6 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d16 | d23 |
|---|---|---|---|---|---|---|
| 1 | 50 | 4.0 | 23.8 | 30.935 | 6.518 | 33.757573 |
| 2 | 60 | not given | not given | 21.69 | 6.056 | 40.369398 |
| 3 | 70 | not given | not given | 15.085 | 5.644 | 46.979116 |
| 4 | 80 | not given | not given | 10.133 | 5.27 | 53.595397 |
| 5 | 90 | not given | not given | 6.28 | 4.935 | 60.203967 |
| 6 | 100 | 6.5 | 12.1 | 3.199 | 4.628 | 66.817756 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 130.643 | 1.8 | 1.834 / 37.2 | element 1 |
| 2 | 33.647 | 4.56 | air |  |
| 3 | 43.314 | 1.53 | 1.7725 / 49.6 | element 2 |
| 4 | 26.035 | 2.47 | air |  |
| 5 | 27.3 | 4.3 | 1.80518 / 25.4 | element 3 |
| 6 | 53.398 | d6 | air |  |
| 7 | 31.774 | 3.2 | 1.713 / 53.8 | element 4 |
| 8 | -931.695 | 6.29 | air |  |
| 9 | 22.05 | 2.87 | 1.734 / 51.5 | element 5 |
| 10 | 68.215 | 1 | air |  |
| 11 | -116.644 | 4.17 | 1.80518 / 25.4 | element 6 |
| 12 | 19.031 | 3.93 | air |  |
| 13 | -24.363 | 2.03 | 1.713 / 53.8 | element 7 |
| 14 | -26.783 | 0.1 | air |  |
| 15 | 75.461 | 2.5 | 1.65844 / 50.9 | element 8 |
| 16 | -36.642 | d16 | air |  |
| 17 | 236.392 | 1.4 | 1.804 / 46.6 | element 9 |
| 18 | 24 | 4.7 | 1.5927 / 35.3 | element 10 |
| 19 | -43.608 | 4.39 | air |  |
| 20 | -37.027 | 1.7 | 1.804 / 46.6 | element 11 |
| 21 | 187.481 | 0.1 | air |  |
| 22 | 36.54 | 1.73 | 1.5927 / 35.3 | element 12 |
| 23 | 50.578 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 50 | mm | 0.2 | printed | lens table of Table 1 in text.md |
| f_2 | focal length | position 2 | 60 | mm | 0.24 | printed | lens table of Table 1 in text.md |
| f_3 | focal length | position 3 | 70 | mm | 0.28 | printed | lens table of Table 1 in text.md |
| f_4 | focal length | position 4 | 80 | mm | 0.32 | printed | lens table of Table 1 in text.md |
| f_5 | focal length | position 5 | 90 | mm | 0.36 | printed | lens table of Table 1 in text.md |
| f_6 | focal length | position 6 | 100 | mm | 0.4 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.