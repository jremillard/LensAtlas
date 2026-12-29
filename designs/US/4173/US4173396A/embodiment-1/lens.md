# Reproduction lens, 5 elements, 150 mm, f/4.5

- lens: US4173396A/embodiment-1
- source: US4173396A
- example: Embodiment 1, in text.md
- type: reproduction lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 150
- f_number: 4.5
- half_field_deg: 28
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by Konishiroku Photo Industry Co., Ltd. from the patent "Copying lens". It has 5
elements with spherical surfaces only. The focal length is 150 mm at f/4.5, with a half field of 28
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.701 | 7.08 | 1.6968 / 55.5 | element 1 |
| 2 | 102.239 | 2.5 | air |  |
| 3 | -421.315 | 2 | 1.59551 / 39.2 | element 2 |
| 4 | 43.423 | 5.57 | air |  |
| 5 | 93.836 | 5.11 | 1.744 / 44.7 | element 3 |
| 6 | -93.836 | 5.57 | air |  |
| 7 | -43.423 | 2 | 1.59551 / 39.2 | element 4 |
| 8 | 421.315 | 2.5 | air |  |
| 9 | -102.239 | 7.08 | 1.6968 / 55.5 | element 5 |
| 10 | -42.701 | 132.486819 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 150 | mm | 0.6 | printed | lens table of Embodiment 1 in text.md |
| f_element3 | focal length of element 3 in air |  | 63.8 | mm | 0.51 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- The image height Y = 160. It is not said for which object distance.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
