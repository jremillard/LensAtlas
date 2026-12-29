# Zoom lens, 13 elements, 76.499 to 291.999 mm, f/4.71 to 5.87

- lens: US5502594A/embodiment-4
- source: US5502594A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 76.499 to 291.999
- f_number: 4.71 to 5.87
- half_field_deg: 16.2 to 4.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens incorporating vibration-proofing
function". It has 13 elements with spherical surfaces only. The focal length is 76.499 to 291.999 mm
at f/4.71 to 5.87, with a half field of 16.2 to 4.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 13. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d9 | d12 | d18 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 76.4992 | 4.71 | 16.2 | 2.43 | 2.9542 | 53.6639 | 24.7698 | 44.8033 |
| 2 | 150 | not given | not given | 28.6704 | 15.5332 | 24.2782 | 17.4831 | 68.8967 |
| 3 | 291.9988 | 5.87 | 4.1 | 60.1162 | 13.9733 | 1.3195 | 1.5011 | 109.3968 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 249.519 | 2 | 1.79631 / 40.9 | element 1 |
| 2 | 76.291 | 7.5 | 1.49782 / 82.6 | element 2 |
| 3 | -357.836 | 0.5 | air |  |
| 4 | 95.779 | 6 | 1.5186 / 70.1 | element 3 |
| 5 | -564.32 | d5 | air |  |
| 6 | -133.39 | 1.7 | 1.744 / 45.1 | element 4 |
| 7 | 45.598 | 1.8 | air |  |
| 8 | 38.299 | 3.8 | 1.64831 / 33.8 | element 5 |
| 9 | 404.759 | d9 | air |  |
| 10 | -61.368 | 1.5 | 1.80218 / 44.7 | element 6 |
| 11 | 38.992 | 5 | 1.64831 / 33.8 | element 7 |
| 12 | -82.355 | d12 | air |  |
| 13 | 148.526 | 4.3 | 1.76684 / 46.8 | element 8 |
| 14 | -44.204 | 1.6 | 1.84666 / 23.8 | element 9 |
| 15 | -86.959 | 0.2 | air |  |
| 16 | 79.739 | 4.5 | 1.62041 / 60.3 | element 10 |
| 17 | -38.089 | 1.6 | 1.80384 / 33.9 | element 11 |
| 18 | -150.489 | d18 | air |  |
| 19 | 751.594 | 3 | 1.84666 / 23.8 | element 12 |
| 20 | -88.822 | 4.3 | air |  |
| 21 | -97.367 | 1.5 | 1.80411 / 46.4 | element 13 |
| 22 | 36.532 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 76.4992 | mm | 0.306 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 150 | mm | 0.6 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 291.9988 | mm | 1.17 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: it is in the fourth lens group. It does not say at what distance, so surface 13 next to it
  is used.
