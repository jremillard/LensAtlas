# Zoom lens, 10 elements, 76.5 to 147 mm, f/4.6

- lens: US4673258A/embodiment-12
- source: US4673258A
- example: Embodiment 12, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 76.5 to 147
- f_number: 4.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Ultra compact zoom lens system". It
has 10 elements with spherical surfaces only. The focal length is 76.5 to 147 mm at f/4.6. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d16 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 76.5 | 4.6 | not given | 4.3 | 15.122 | 19.115 | 36.207948 |
| 2 | 100 | 4.6 | not given | 16.056 | 9.898 | 12.583 | 47.964117 |
| 3 | 147 | 4.6 | not given | 34.537 | 2.5 | 1.5 | 66.44265 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.03 | 1.8 | 1.80518 / 25.43 | element 1 |
| 2 | 31.921 | 1 | air |  |
| 3 | 33.537 | 5 | 1.62135 / 61.28 | element 2 |
| 4 | 2340.933 | d4 | air |  |
| 5 | -32.669 | 1.4 | 1.7885 / 45.68 | element 3 |
| 6 | 36.653 | 1.85 | air |  |
| 7 | -102.068 | 1.688 | 1.57135 / 52.85 | element 4 |
| 8 | 239.542 | 0.25 | air |  |
| 9 | 51.614 | 3.5 | 1.8075 / 35.45 | element 5 |
| 10 | -42.375 | d10 | air |  |
| 11 | -174.687 | 2.5 | 1.4952 / 79.74 | element 6 |
| 12 | -36.47 | 0.12 | air |  |
| 13 | 73.08 | 4.8 | 1.4952 / 79.74 | element 7 |
| 14 | -24.742 | 0.6 | air |  |
| 15 | -23.62 | 1.5 | 1.84666 / 23.83 | element 8 |
| 16 | -39.051 | d16 | air |  |
| 17 | -96.641 | 3.3 | 1.67339 / 29.25 | element 9 |
| 18 | -27.905 | 1.8 | 1.6516 / 58.6 | element 10 |
| 19 | 41.773 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 76.5 | mm | 0.306 | printed | lens table of Embodiment 12 in text.md |
| f_2 | focal length | position 2 | 100 | mm | 0.4 | printed | lens table of Embodiment 12 in text.md |
| f_3 | focal length | position 3 | 147 | mm | 0.588 | printed | lens table of Embodiment 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Corrected on 2026-12-30: the Abbe number of surface 17 is 29.25, not 20.25. The patent prints
  20.25. The other lenses of this patent print 29.25 for the same index. Of 49 patents in LensAtlas
  with this index, 39 print an Abbe number within 0.25 of 29.25. The focus for blue and red light
  (486 and 656 nm) then differs by 0.22 % of the focal length instead of 0.98 %.
