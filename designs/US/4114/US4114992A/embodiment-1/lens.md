# Camera lens, 5 elements, 100 mm, f/2.8

- lens: US4114992A/embodiment-1
- source: US4114992A
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Variant Ernostar type long focus lens
system". It has 5 elements with spherical surfaces only. The focal length is 100 mm at f/2.8.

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
| 1 | 35.69 | 4.539 | 1.66672 / 48.32 | element 1 |
| 2 | 133.29 | 0.069 | air |  |
| 3 | 34.416 | 3.191 | 1.62299 / 58.14 | element 2 |
| 4 | 52.578 | 0.056 | air |  |
| 5 | 30.924 | 5.152 | 1.60311 / 60.7 | element 3 |
| 6 | 38.925 | 2.5 | air |  |
| 7 | 84.143 | 3.827 | 1.78472 / 25.71 | element 4 |
| 8 | 18.793 | 28.747 | air |  |
| 9 | 52.057 | 3.039 | 1.76182 / 26.55 | element 5 |
| 10 | 114.604 | 42.712692 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 42.713 | mm | 0.171 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
