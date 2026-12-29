# Zoom lens, 22 elements, 12.7 to 70 mm, f/1.5

- lens: US4874231A/embodiment-3
- source: US4874231A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 22
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.7 to 70
- f_number: 1.5
- half_field_deg: 33.15 to 6.7
- wavelength_um: 0.5461
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 22 elements with spherical
surfaces only. The focal length is 12.7 to 70 mm at f/1.5, with a half field of 33.15 to 6.7
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 26. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d13 | d20 | d23 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 12.7 | 1.5 | 33.15 | 0.588 | 71.666 | 11.846 | 9.302 |
| 2 | 40 | 1.5 | not given | 49.862 | 8.299 | 19.439 | 15.802 |
| 3 | 70 | 1.5 | 6.7 | 65.024 | 6.185 | 12.891 | 9.302 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 352.819 | 3.4 | 1.62287 / 60.14 | element 1 |
| 2 | 112.285 | 20 | air |  |
| 3 | -259.369 | 2.5 | 1.62287 / 60.14 | element 2 |
| 4 | 147.129 | 1 | air |  |
| 5 | 127.563 | 8 | 1.86954 / 23.01 | element 3 |
| 6 | 221.257 | 9.351 | air |  |
| 7 | 342.701 | 3.3 | 1.86954 / 23.01 | element 4 |
| 8 | 110.315 | 23.5 | 1.49926 / 82.52 | element 5 |
| 9 | -141.122 | 0.2 | air |  |
| 10 | 125.876 | 13.7 | 1.60548 / 60.64 | element 6 |
| 11 | -406.401 | 0.2 | air |  |
| 12 | 78.871 | 11.8 | 1.49926 / 82.52 | element 7 |
| 13 | 268.252 | d13 | air |  |
| 14 | 108.635 | 1.2 | 1.61992 / 54.01 | element 8 |
| 15 | 23.195 | 11.2 | air |  |
| 16 | -137.323 | 1.2 | 1.6254 / 57.03 | element 9 |
| 17 | 43.672 | 1.6 | air |  |
| 18 | 33.753 | 16.7 | 1.6553 / 38.18 | element 10 |
| 19 | -26.661 | 1.2 | 1.748 / 49.52 | element 11 |
| 20 | 179.896 | d20 | air |  |
| 21 | -44.766 | 1.5 | 1.72342 / 50.19 | element 12 |
| 22 | 250 | 3.4 | 1.81267 / 25.35 | element 13 |
| 23 | -149.383 | d23 | air |  |
| 24 | -93.667 | 4 | 1.76258 / 31.62 | element 14 |
| 25 | -50.815 | d25 | air |  |
| 26 | 64.773 | 10 | 1.55098 / 45.87 | element 15 |
| 27 | -40.425 | 2 | 1.80824 / 46.54 | element 16 |
| 28 | -147.189 | 10 | air |  |
| 29 | -56 | 2 | 1.67303 / 57.53 | element 17 |
| 30 | 145.269 | 11 | air |  |
| 31 | 211.361 | 9 | 1.51872 / 64.1 | element 18 |
| 32 | -53.38 | 0.2 | air |  |
| 33 | 173.525 | 7 | 1.56606 / 60.69 | element 19 |
| 34 | -122.09 | 0.2 | air |  |
| 35 | 155.69 | 2.5 | 1.79181 / 26.05 | element 20 |
| 36 | 38.224 | 13 | 1.49926 / 82.52 | element 21 |
| 37 | -562.364 | 0.2 | air |  |
| 38 | 45.431 | 7.5 | 1.51872 / 64.1 | element 22 |
| 39 | 143.237 | 5 | air |  |
| 40 | infinity | 18.5 | 1.51872 / 64.1 |  |
| 41 | infinity | 50.5 | 1.69978 / 55.6 |  |
| 42 | infinity | 12.04 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.7 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 40 | mm | 0.16 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 70 | mm | 0.28 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the claims put it between the fourth and the fifth lens unit.
