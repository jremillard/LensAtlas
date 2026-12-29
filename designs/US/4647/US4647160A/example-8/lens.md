# Zoom lens, 13 elements, 100 to 282.8 mm, f/4

- lens: US4647160A/example-8
- source: US4647160A
- example: Example 8, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 282.8
- f_number: 4
- half_field_deg: 37.1 to 14.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Small-sized wide angle zoom objective". It
has 13 elements with spherical surfaces only. The focal length is 100 to 282.8 mm at f/4, with a
half field of 37.1 to 14.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d20 | d23 |
|---|---|---|---|---|---|---|
| 1 | 100 | 4 | 37.1 | 162.172 | 13.745 | 124.908996 |
| 2 | 189.7 | 4 | not given | 46.79 | 83.638 | 124.944146 |
| 3 | 282.8 | 4 | 14.8 | 4.415 | 156.22 | 124.991076 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 493.48 | 22.6 | 1.58913 / 61 | element 1 |
| 2 | 43207.35 | 0.56 | air |  |
| 3 | 271.1 | 7.23 | 1.804 / 46.6 | element 2 |
| 4 | 83.08 | 36.24 | air |  |
| 5 | 1141.79 | 20.35 | 1.63636 / 35.4 | element 3 |
| 6 | -169.91 | 5.28 | 1.816 / 46.6 | element 4 |
| 7 | 348.65 | 8.15 | air |  |
| 8 | 134.93 | 11.19 | 1.84666 / 23.9 | element 5 |
| 9 | 216.32 | d9 | air |  |
| 10 | 193.19 | 9.57 | 1.6516 / 58.6 | element 6 |
| 11 | -2225.65 | 9.47 | air |  |
| 12 | 104.05 | 14.53 | 1.6516 / 58.6 | element 7 |
| 13 | 300.97 | 0.56 | air |  |
| 14 | 101.53 | 15.09 | 1.6516 / 58.6 | element 8 |
| 15 | 286.37 | 4.5 | air |  |
| 16 | -13040.32 | 13.16 | 1.84666 / 23.9 | element 9 |
| 17 | -295.65 | 5.62 | 1.80518 / 25.4 | element 10 |
| 18 | 64.59 | 10.12 | air |  |
| 19 | 443.95 | 11.21 | 1.7495 / 35.3 | element 11 |
| 20 | -197.19 | d20 | air |  |
| 21 | -224.63 | 4.88 | 1.804 / 46.6 | element 12 |
| 22 | -925.08 | 17.63 | 1.57501 / 41.5 | element 13 |
| 23 | -166.38 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 189.7 | mm | 0.759 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 282.8 | mm | 1.13 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says only that it is best placed inside the second unit or next to it.
