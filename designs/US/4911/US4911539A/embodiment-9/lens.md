# Zoom lens, 10 elements, 36.04 to 78.004 mm, f/3.6 to 7.8

- lens: US4911539A/embodiment-9
- source: US4911539A
- example: Embodiment 9, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.04 to 78.004
- f_number: 3.6 to 7.8
- half_field_deg: 30.35 to 15.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Micro zoom lens". It has 10 elements with
spherical surfaces only. The focal length is 36.04 to 78.004 mm at f/3.6 to 7.8, with a half field
of 30.35 to 15.55 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d13 | d19 |
|---|---|---|---|---|---|
| 1 | 36.0401 | 3.6 | 30.35 | 10.2852 | 10.113019 |
| 2 | 53.963 | not given | not given | 4.8152 | 28.035112 |
| 3 | 78.0039 | 7.8 | 15.55 | 1.4252 | 52.108564 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.99 | 2.95 | 1.552 / 49.7 | element 1 |
| 2 | 41.899 | 1.4 | air |  |
| 3 | -25.049 | 1.5 | 1.80411 / 46.4 | element 2 |
| 4 | 163.217 | 1.2 | air |  |
| 5 | -15.937 | 2 | 1.62606 / 39.2 | element 3 |
| 6 | -21.151 | 0.2 | air |  |
| 7 | 117.271 | 3 | 1.80384 / 33.9 | element 4 |
| 8 | -40.288 | 0.2 | air |  |
| 9 | 38.442 | 4 | 1.51823 / 59 | element 5 |
| 10 | -10.289 | 1 | 1.86074 / 23 | element 6 |
| 11 | -17.19 | 2.56 | air |  |
| 12 | -87.498 | 1.2 | 1.7552 / 27.6 | element 7 |
| 13 | -44.78 | d13 | air |  |
| 14 | -39.678 | 2.7 | 1.79504 / 28.6 | element 8 |
| 15 | -14.835 | 1.66 | air |  |
| 16 | -12.767 | 1.4 | 1.878 / 38.2 | element 9 |
| 17 | -46.252 | 1.9 | air |  |
| 18 | -17.23 | 1.3 | 1.80411 / 46.4 | element 10 |
| 19 | -44.431 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.0401 | mm | 0.144 | printed | lens table of Embodiment 9 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 10.0914 | mm | 0.0404 | printed | lens table of Embodiment 9 in text.md |
| f_2 | focal length | position 2 | 53.963 | mm | 0.216 | printed | lens table of Embodiment 9 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 27.9725 | mm | 0.112 | printed | lens table of Embodiment 9 in text.md |
| f_3 | focal length | position 3 | 78.0039 | mm | 0.312 | printed | lens table of Embodiment 9 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 51.9575 | mm | 0.208 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
