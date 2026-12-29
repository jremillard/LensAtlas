# Zoom lens, 13 elements, 28.8 to 82.5 mm, f/3.6 to 4.63

- lens: US4591235A/embodiment-1
- source: US4591235A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 82.5
- f_number: 3.6 to 4.63
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 13
elements with spherical surfaces only. The focal length is 28.8 to 82.5 mm at f/3.6 to 4.63, with a
half field of 38 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d14 | d17 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 3.6 | 38 | 41.48 | 4.2 | 18.85 | 38.767205 |
| 2 | 50 | 4 | not given | 14.19 | 11.57 | 11.49 | 46.132294 |
| 3 | 82.5 | 4.63 | not given | 0.8 | 21.55 | 1.5 | 56.126262 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 333.333 | 1.7 | 1.7725 / 49.8 | element 1 |
| 2 | 37.379 | 6 | air |  |
| 3 | 374.702 | 5 | 1.80741 / 31.6 | element 2 |
| 4 | -68.96 | 0.12 | air |  |
| 5 | -175.441 | 1.6 | 1.7725 / 49.8 | element 3 |
| 6 | 35.419 | 1.8 | air |  |
| 7 | 30.978 | 2.7 | 1.84666 / 23.9 | element 4 |
| 8 | 42.047 | d8 | air |  |
| 9 | 36.673 | 1.1 | 1.834 / 37.1 | element 5 |
| 10 | 18.006 | 7.8 | 1.6968 / 56.5 | element 6 |
| 11 | -35.528 | 1.1 | 1.75 / 25.1 | element 7 |
| 12 | -104.959 | 0.12 | air |  |
| 13 | 31.099 | 2.6 | 1.618 / 63.5 | element 8 |
| 14 | 88.117 | d14 | air |  |
| 15 | -102.718 | 2.2 | 1.80518 / 25.4 | element 9 |
| 16 | -26.126 | 1 | 1.7425 / 52.5 | element 10 |
| 17 | 37.626 | d17 | air |  |
| 18 | 116.519 | 5 | 1.6405 / 60.1 | element 11 |
| 19 | -31.574 | 0.12 | air |  |
| 20 | 134.73 | 3.2 | 1.67 / 57.1 | element 12 |
| 21 | -64.837 | 2 | air |  |
| 22 | -27.714 | 1.4 | 1.7569 / 31.8 | element 13 |
| 23 | -831.721 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 82.5 | mm | 0.33 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the text gives a full angle of about 76 degrees at the wide end for the lenses of this
  invention, not for this table alone.
- Stop: the text recommends a place at the third lens group, without a distance.
