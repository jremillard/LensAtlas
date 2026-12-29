# Zoom lens, 11 elements, 1 to 1.88 mm, f/4

- lens: US4315669A/embodiment-2
- source: US4315669A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.88
- f_number: 4
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Wide-angle zoom lens system". It has 11
elements with spherical surfaces only. The focal length is 1 to 1.88 mm at f/4, with a half field of
40 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 11. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d22 |
|---|---|---|---|---|---|
| 1 | 1 | 4 | 40 | 1.1943 | 1.463793 |
| 2 | 1.37 | 4 | not given | 0.5666 | 1.73232 |
| 3 | 1.88 | 4 | not given | 0.111 | 2.097186 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.3277 | 0.1357 | 1.713 / 53.9 | element 1 |
| 2 | 14.5781 | 0.0058 | air |  |
| 3 | 3.1014 | 0.0581 | 1.713 / 53.9 | element 2 |
| 4 | 0.7204 | 0.2829 | air |  |
| 5 | -17.4817 | 0.1357 | 1.589 / 48.6 | element 3 |
| 6 | -2.1 | 0.0388 | air |  |
| 7 | -1.8801 | 0.0465 | 1.7352 / 41.1 | element 4 |
| 8 | 1.4365 | 0.031 | air |  |
| 9 | 1.1545 | 0.1357 | 1.71736 / 29.5 | element 5 |
| 10 | -40.589 | d10 | air |  |
| 11 | 2.3963 | 0.1163 | 1.62041 / 60.3 | element 6 |
| 12 | -7.0647 | 0.0047 | air |  |
| 13 | 1.1393 | 0.0969 | 1.62041 / 60.3 | element 7 |
| 14 | 2.3038 | 0.0058 | air |  |
| 15 | 0.7837 | 0.1744 | 1.7352 / 41.1 | element 8 |
| 16 | 7.5932 | 0.0388 | air |  |
| 17 | -3.7026 | 0.0388 | 1.7847 / 26.2 | element 9 |
| 18 | 0.8025 | 0.093 | air |  |
| 19 | 2.1128 | 0.0388 | 1.7847 / 26.2 | element 10 |
| 20 | 0.908 | 0.0775 | air |  |
| 21 | 4.3097 | 0.1163 | 1.65016 / 39.4 | element 11 |
| 22 | -0.9599 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 1.37 | mm | 0.006 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 1.88 | mm | 0.00752 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the text gives a full angle of 80 degrees at the wide end for the lenses of this invention.
- Stop: the text says that it is in the variable space between the front and the rear group.
