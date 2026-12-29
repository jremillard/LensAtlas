# Reproduction lens, 5 elements, 150 mm, f/4.5

- lens: US4173396A/embodiment-4
- source: US4173396A
- example: Embodiment 4, in text.md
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
| 1 | 49.814 | 9.99 | 1.6968 / 55.5 | element 1 |
| 2 | 90.792 | 2.99 | air |  |
| 3 | -352.325 | 4 | 1.5927 / 35.3 | element 2 |
| 4 | 48.764 | 2.86 | air |  |
| 5 | 80 | 10 | 1.8061 / 40.9 | element 3 |
| 6 | -80 | 2.86 | air |  |
| 7 | -48.764 | 4 | 1.5927 / 35.3 | element 4 |
| 8 | 352.325 | 2.99 | air |  |
| 9 | -90.792 | 9.99 | 1.6968 / 55.5 | element 5 |
| 10 | -49.814 | 129.706725 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 150 | mm | 0.6 | printed | lens table of Embodiment 4 in text.md |
| f_element3 | focal length of element 3 in air |  | 51.05 | mm | 0.408 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
