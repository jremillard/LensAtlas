# Camera lens, 3 elements, 70 mm, f/5.6

- lens: US4634235A/embodiment-6-main-lens
- source: US4634235A
- example: Embodiment 6, main lens, in text.md
- type: camera lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 70
- f_number: 5.6
- half_field_deg: 17.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Ricoh Company, Ltd. from the patent "Lens system capable of converting focal length
by addition of a lens". It has 3 elements with spherical surfaces only. The focal length is 70 mm at
f/5.6, with a half field of 17.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.699 | 7 | 1.7725 / 49.62 | element 1 |
| 2 | 42.908 | 1.4 | air |  |
| 3 | -144.309 | 2.49 | 1.72825 / 28.32 | element 2 |
| 4 | 18.009 | 3.14 | air |  |
| 5 | 47.519 | 3.09 | 1.834 / 37.34 | element 3 |
| 6 | -71.59 | 55.101121 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 70 | mm | 0.28 | printed | lens table of Embodiment 6, main lens in text.md |
| bf | paraxial focus from the last surface of the table |  | 55.1 | mm | 0.22 | printed | lens table of Embodiment 6, main lens in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
