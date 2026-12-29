# Zoom lens, 17 elements, 82 to 196 mm, f/2.88

- lens: US5309284A/embodiment-6
- source: US5309284A
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 82 to 196
- f_number: 2.88
- half_field_deg: 15.14 to 6.14
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Great relative aperture telephoto zoom lens". It
has 17 elements with spherical surfaces only. The focal length is 82 to 196 mm at f/2.88, with a
half field of 15.14 to 6.14 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 21. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d15 | d20 | d30 |
|---|---|---|---|---|---|---|---|
| 1 | 82 | 2.88 | 15.14 | 2.2927 | 26.6315 | 17.889 | 54.09964 |
| 2 | 196 | 2.88 | 6.14 | 38.3507 | 3.2057 | 5.2568 | 54.10051 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 99.869 | 2 | 1.79504 / 28.6 | element 1 |
| 2 | 75.701 | 11 | 1.49782 / 82.6 | element 2 |
| 3 | -491.834 | 11.692 | air |  |
| 4 | 79.943 | 3.5 | 1.80458 / 25.5 | element 3 |
| 5 | 71.402 | 10 | 1.49782 / 82.6 | element 4 |
| 6 | 427.132 | 0.9461 | air |  |
| 7 | 454.516 | 3 | 1.6968 / 55.6 | element 5 |
| 8 | 175.947 | d8 | air |  |
| 9 | -333.681 | 2 | 1.56384 / 60.8 | element 6 |
| 10 | 47.073 | 5 | air |  |
| 11 | -94.026 | 2 | 1.64 / 60 | element 7 |
| 12 | 40.612 | 5.6 | 1.7847 / 26.1 | element 8 |
| 13 | -2194.651 | 2.5 | air |  |
| 14 | -70.512 | 2.5 | 1.64 / 60 | element 9 |
| 15 | 228.02 | d15 | air |  |
| 16 | 178.994 | 5 | 1.51835 / 60.3 | element 10 |
| 17 | -98.312 | 0.2 | air |  |
| 18 | 234.812 | 7 | 1.56384 / 60.8 | element 11 |
| 19 | -42.14 | 2.3 | 1.75692 / 31.7 | element 12 |
| 20 | -132.926 | d20 | air |  |
| 21 | 34.737 | 7 | 1.49782 / 82.6 | element 13 |
| 22 | 271.303 | 0.2 | air |  |
| 23 | 46.041 | 5 | 1.56384 / 60.8 | element 14 |
| 24 | 109.813 | 1 | air |  |
| 25 | 163.061 | 3 | 1.75692 / 31.7 | element 15 |
| 26 | 36.707 | 19.22 | air |  |
| 27 | 73.355 | 5.5 | 1.59507 / 35.5 | element 16 |
| 28 | -90.783 | 5.26 | air |  |
| 29 | -30.751 | 3 | 1.79668 / 45.4 | element 17 |
| 30 | -60.914 | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 82 | mm | 0.328 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 196 | mm | 0.784 | printed | lens table of Embodiment 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 54.0985 | mm | 0.216 | printed | lens table of Embodiment 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 54.0985 | mm | 0.216 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts it between the third and the fourth lens group. It does not say at what
  distance, so surface 21 next to it is used.
