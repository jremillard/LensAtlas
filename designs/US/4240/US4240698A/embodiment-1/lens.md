# Zoom lens, 17 elements, 1 to 7.609 mm, f/1.4

- lens: US4240698A/embodiment-1
- source: US4240698A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 7.609
- f_number: 1.4
- half_field_deg: 25 to 3.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Large aperture zoom lens". It has 17 elements
with spherical surfaces only. The focal length is 1 to 7.609 mm at f/1.4, with a half field of 25 to
3.5 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d34 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.4 | 25 | 0.181 | 5.056 | 0.296 | 1.187127 |
| 2 | 3.444 | 1.4 | not given | 3.613 | 1.195 | 0.725 | 1.187802 |
| 3 | 7.609 | 1.4 | 3.5 | 4.856 | 0.381 | 0.296 | 1.188817 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.263 | 0.39 | 1.80518 / 25.4 | element 1 |
| 2 | 6.42 | 0.481 | air |  |
| 3 | 6.884 | 1.471 | 1.60311 / 60.7 | element 2 |
| 4 | -18.021 | 0.013 | air |  |
| 5 | 5.693 | 0.847 | 1.60311 / 60.7 | element 3 |
| 6 | 12.12 | d6 | air |  |
| 7 | 6.409 | 0.13 | 1.66672 / 48.3 | element 4 |
| 8 | 1.837 | 0.64 | air |  |
| 9 | -2.529 | 0.13 | 1.66672 / 48.3 | element 5 |
| 10 | 2.18 | 0.462 | 1.80518 / 25.4 | element 6 |
| 11 | 37.96 | d11 | air |  |
| 12 | -3.071 | 0.13 | 1.62299 / 58.2 | element 7 |
| 13 | 5.456 | 0.243 | 1.80518 / 25.4 | element 8 |
| 14 | 20.375 | d14 | air |  |
| 15 | -13.911 | 0.335 | 1.60311 / 60.7 | element 9 |
| 16 | -3.312 | 0.013 | air |  |
| 17 | 10.06 | 0.338 | 1.60311 / 60.7 | element 10 |
| 18 | -9.495 | 0.13 | air |  |
| 19 | infinity | 1.43 | 1.51633 / 64.1 |  |
| 20 | infinity | 0.78 | air |  |
| 21 | 2.729 | 0.393 | 1.62299 / 58.2 | element 11 |
| 22 | 16.236 | 0.013 | air |  |
| 23 | 1.483 | 0.542 | 1.62299 / 58.2 | element 12 |
| 24 | 2.938 | 0.233 | 1.80518 / 25.4 | element 13 |
| 25 | 1.06 | 0.847 | air |  |
| 26 | -1.404 | 0.189 | 1.80518 / 25.4 | element 14 |
| 27 | 5.718 | 0.414 | 1.65844 / 50.9 | element 15 |
| 28 | -1.994 | 0.229 | air |  |
| 29 | 24.862 | 0.353 | 1.60342 / 38 | element 16 |
| 30 | -2.808 | 0.013 | air |  |
| 31 | 2.852 | 0.33 | 1.62004 / 36.3 | element 17 |
| 32 | -30.748 | 0.156 | air |  |
| 33 | infinity | 0.884 | 1.63854 / 55.4 |  |
| 34 | infinity | d34 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 3.444 | mm | 0.0138 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 7.609 | mm | 0.0304 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
