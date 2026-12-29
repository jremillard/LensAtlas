# Reproduction lens, 6 elements, 100 mm, f/4.5

- lens: US5285319A/embodiment-4
- source: US5285319A
- example: Embodiment 4, in text.md
- type: reproduction lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4.5
- half_field_deg: 19.4
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by Ricoh Company, Ltd. from the patent "Scanner lens for reading". It has 6
elements with spherical surfaces only. The focal length is 100 mm at f/4.5, with a half field of
19.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 19.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.209 | 6.38 | 1.713 / 53.8 | element 1 |
| 2 | 97.428 | 3.66 | air |  |
| 3 | 34.641 | 6.03 | 1.726 / 53.6 | element 2 |
| 4 | 130.33 | 2.55 | 1.6765 / 37.5 | element 3 |
| 5 | 22.98 | 25.65 | air |  |
| 6 | -22.087 | 2.55 | 1.72047 / 34.7 | element 4 |
| 7 | -119.305 | 6.38 | 1.755 / 52.3 | element 5 |
| 8 | -30.28 | 3.83 | air |  |
| 9 | -195.866 | 6.64 | 1.7725 / 49.6 | element 6 |
| 10 | -53.767 | 64.496517 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 4 in text.md |
| f_element1 | focal length of element 1 in air |  | 100 | mm | 0.8 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
