# Zoom lens, 21 elements, 12.8 to 67.5 mm, f/1.5

- lens: US4874231A/embodiment-1
- source: US4874231A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.8 to 67.5
- f_number: 1.5
- half_field_deg: 33.05 to 6.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 21 elements and one aspheric
surface. The focal length is 12.8 to 67.5 mm at f/1.5, with a half field of 33.05 to 6.7 degrees.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d13 | d20 | d22 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 12.8 | 1.5 | 33.05 | 0.629 | 66.296 | 12.426 | 6.598 |
| 2 | 40 | 1.5 | not given | 48.012 | 5.582 | 17.256 | 15.098 |
| 3 | 67.5 | 1.5 | 6.7 | 61.783 | 5.812 | 13.255 | 5.098 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 339.738 | 3.4 | 1.62287 / 60.14 | element 1 |
| 2 | 108.122 | 20 | air |  |
| 3 | -249.753 | 2.5 | 1.62287 / 60.14 | element 2 |
| 4 | 141.674 | 1 | air |  |
| 5 | 122.834 | 8 | 1.86954 / 23.01 | element 3 |
| 6 | 213.054 | 9.351 | air |  |
| 7 | 317.399 | 3.3 | 1.86954 / 23.01 | element 4 |
| 8 | 109.776 | 23.5 | 1.49926 / 82.52 | element 5 |
| 9 | -133.088 | 0.2 | air |  |
| 10 | 125.476 | 13.7 | 1.59527 / 67.87 | element 6 |
| 11 | -472.357 | 0.2 | air |  |
| 12 | 77.994 | 11.8 | 1.49926 / 82.52 | element 7 |
| 13 | 324.018 | d13 | air |  |
| 14 | 107.528 | 1.2 | 1.61992 / 54.01 | element 8 |
| 15 | 22.959 | 11.2 | air |  |
| 16 | -106.622 | 1.2 | 1.6254 / 57.03 | element 9 |
| 17 | 51.368 | 1.6 | air |  |
| 18 | 35.182 | 16.7 | 1.6553 / 38.18 | element 10 |
| 19 | -25.804 | 1.2 | 1.748 / 49.52 | element 11 |
| 20 | 182.729 | d20 | air |  |
| 21 | -43.137 | 1.5 | 1.72342 / 50.19 | element 12 |
| 22 | -120.634 | d22 | air |  |
| 23 | -65.472 | 4 | 1.86954 / 23.01 | element 13 |
| 24 | -47.715 | d24 | air |  |
| 25 | 63.154 | 12.5 | 1.60718 / 38.03 | element 14 |
| 26 | -39.449 | 2 | 1.80824 / 46.54 | element 15 |
| 27 | -143.65 | 10 | air | asphere |
| 28 | -52.49 | 2 | 1.69978 / 55.6 | element 16 |
| 29 | 142.269 | 11 | air |  |
| 30 | 215.187 | 10 | 1.51872 / 64.1 | element 17 |
| 31 | -51.841 | 0.2 | air |  |
| 32 | 236.399 | 10 | 1.52037 / 69.98 | element 18 |
| 33 | -112.413 | 0.2 | air |  |
| 34 | 142.608 | 2.5 | 1.81267 / 25.35 | element 19 |
| 35 | 38.435 | 13.5 | 1.49926 / 82.52 | element 20 |
| 36 | -285.137 | 0.2 | air |  |
| 37 | 42.377 | 8.5 | 1.52037 / 69.98 | element 21 |
| 38 | 135.289 | 5 | air |  |
| 39 | infinity | 18.5 | 1.51872 / 64.1 |  |
| 40 | infinity | 50.5 | 1.69978 / 55.6 |  |
| 41 | infinity | 11.89 | air | to the image |

Materials are index / Abbe number.

| surface | K | A2 | A3 | A4 |
|---|---|---|---|---|
| 27 | 0 | 1.6906E-07 | -2.3358E-10 | 1.7495E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.8 | mm | 0.0512 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 40 | mm | 0.16 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 67.5 | mm | 0.27 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
