# Zoom lens, 22 elements, 72.53 to 194.97 mm, f/2.9

- lens: US6646804B2/example-4
- source: US6646804B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 22
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.53 to 194.97
- f_number: 2.9
- half_field_deg: 17.1 to 6.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and optical apparatus using
the same". It has 22 elements with spherical surfaces only. The focal length is 72.53 to 194.97 mm
at f/2.9, with a half field of 17.1 to 6.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 24.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d9 | d16 | d21 | d41 |
|---|---|---|---|---|---|---|---|---|
| 1 | 72.53 | 2.9 | 17.1 | 0.45 | 11.28 | 30.85 | 6.11 | 52.524605 |
| 2 | 99.47 | 2.9 | not given | 11.63 | 12.97 | 23.88 | 0.2 | 52.52507 |
| 3 | 194.97 | 2.9 | 6.2 | 21.63 | 26.71 | 0.15 | 0.2 | 52.498931 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 113.707 | 2.8 | 1.7618 / 27.1 | element 1 |
| 2 | 69.528 | 0.43 | air |  |
| 3 | 69.049 | 12.74 | 1.497 / 81.5 | element 2 |
| 4 | -308.469 | 0.1 | air |  |
| 5 | 73.095 | 7.94 | 1.497 / 81.5 | element 3 |
| 6 | 392.342 | d6 | air |  |
| 7 | 979.779 | 2.96 | 1.80809 / 22.8 | element 4 |
| 8 | -254.05 | 1.4 | 1.6516 / 58.5 | element 5 |
| 9 | 87.091 | d9 | air |  |
| 10 | 153.16 | 1.4 | 1.72825 / 28.5 | element 6 |
| 11 | 36.92 | 4.88 | air |  |
| 12 | -130.193 | 1.4 | 1.48749 / 70.2 | element 7 |
| 13 | 38.438 | 5.24 | 1.84666 / 23.8 | element 8 |
| 14 | 960.814 | 2.88 | air |  |
| 15 | -52.962 | 1.4 | 1.726 / 53.6 | element 9 |
| 16 | -1060.876 | d16 | air |  |
| 17 | 6450.021 | 2.5 | 1.81554 / 44.4 | element 10 |
| 18 | -154.954 | 0.15 | air |  |
| 19 | 139.424 | 6.11 | 1.497 / 81.5 | element 11 |
| 20 | -46.016 | 1.45 | 1.801 / 35 | element 12 |
| 21 | -124.015 | d21 | air |  |
| 22 | 51.975 | 3.56 | 1.84666 / 23.8 | element 13 |
| 23 | 138.077 | 1.5 | air |  |
| 24 | infinity | 8.6 | air | stop |
| 25 | 40.516 | 3.14 | 1.788 / 47.4 | element 14 |
| 26 | 74.677 | 0 | air |  |
| 27 | 74.675 | 1 | 1.80809 / 22.8 | element 15 |
| 28 | 21.524 | 0 | air |  |
| 29 | 21.394 | 7.5 | 1.58913 / 61.1 | element 16 |
| 30 | -195.49 | 2.78 | air |  |
| 31 | 386.103 | 1.4 | 1.801 / 35 | element 17 |
| 32 | 43.907 | 2.09 | air |  |
| 33 | -264.153 | 1.4 | 1.58875 / 51.2 | element 18 |
| 34 | 22.28 | 4 | 1.84666 / 23.8 | element 19 |
| 35 | 32.432 | 4.15 | air |  |
| 36 | 62.047 | 11.62 | 1.60323 / 42.3 | element 20 |
| 37 | -21.742 | 0.18 | air |  |
| 38 | -21.336 | 1.2 | 1.83481 / 42.7 | element 21 |
| 39 | -88.906 | 8.51 | air |  |
| 40 | 71.082 | 5.5 | 1.726 / 53.6 | element 22 |
| 41 | -1405.961 | d41 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.53 | mm | 0.29 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 99.47 | mm | 0.398 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 194.97 | mm | 0.78 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
