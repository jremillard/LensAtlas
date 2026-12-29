# Zoom lens, 13 elements, 28.8 to 82 mm, f/4

- lens: US4726667A/example-5
- source: US4726667A
- example: Example 5, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 82
- f_number: 4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Focusing method in optical lens
system with variable focal length". It has 13 elements with spherical surfaces only. The focal
length is 28.8 to 82 mm at f/4. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d12 | d17 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 4 | not given | 43.46 | 3.01 | 16.42 | 36.823431 |
| 2 | 52 | 4 | not given | 14.07 | 8.39 | 10.07 | 51.302303 |
| 3 | 82 | 4 | not given | 1.98 | 15.96 | 4.32 | 65.473476 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 354.171 | 3.31 | 1.691 / 54.8 | element 1 |
| 2 | -1766.39 | 0.1 | air |  |
| 3 | 148.147 | 1.97 | 1.83481 / 42.7 | element 2 |
| 4 | 31.834 | 7.47 | air |  |
| 5 | -609.3 | 1.94 | 1.48749 / 70.1 | element 3 |
| 6 | 26.515 | 5.93 | 1.78472 / 25.7 | element 4 |
| 7 | 50.157 | d7 | air |  |
| 8 | 53.467 | 4.05 | 1.62041 / 60.3 | element 5 |
| 9 | -97.436 | 0.1 | air |  |
| 10 | 34.177 | 6.99 | 1.72916 / 54.7 | element 6 |
| 11 | -33.472 | 1.77 | 1.80518 / 25.4 | element 7 |
| 12 | 240.699 | d12 | air |  |
| 13 | -54.206 | 2.4 | 1.7552 / 27.5 | element 8 |
| 14 | -23.161 | 1.4 | 1.49782 / 66.8 | element 9 |
| 15 | 55.692 | 0.87 | air |  |
| 16 | -259.29 | 1.22 | 1.79952 / 42.2 | element 10 |
| 17 | 92.351 | d17 | air |  |
| 18 | 133.429 | 8.2 | 1.55963 / 61.2 | element 11 |
| 19 | -15.102 | 1.52 | 1.834 / 37.2 | element 12 |
| 20 | -37.893 | 0.1 | air |  |
| 21 | 2077.73 | 2.55 | 1.834 / 37.2 | element 13 |
| 22 | -102.532 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 52 | mm | 0.208 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 82 | mm | 0.328 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
