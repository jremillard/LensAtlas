# Reproduction lens, 3 elements, 100 mm, f/8

- lens: US4234243A/embodiment-2
- source: US4234243A
- example: Embodiment 2, in text.md
- type: reproduction lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by Olympus Optical Co., Ltd. from the patent "Reducing lens system". It has 3
elements with spherical surfaces only. The focal length is 100 mm at f/8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.132 | 12.451 | 1.6516 / 58.7 | element 1 |
| 2 | -1513.905 | 12.257 | air |  |
| 3 | -47.702 | 2.711 | 1.64769 / 33.8 | element 2 |
| 4 | 37.053 | 8.934 | air |  |
| 5 | 122.6 | 12.946 | 1.72916 / 54.7 | element 3 |
| 6 | -43.053 | 83.84749 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 2 in text.md |
| f_element1 | focal length of element 1 in air |  | 73.262 | mm | 0.586 | printed | lens table of Embodiment 2 in text.md |
| f_element2 | focal length of element 2 in air |  | -31.798 | mm | 0.254 | printed | lens table of Embodiment 2 in text.md |
| f_element3 | focal length of element 3 in air |  | 45.188 | mm | 0.362 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- The reduction ratio of 1/10 that the text gives for these lenses. The object distance is not
  printed.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
