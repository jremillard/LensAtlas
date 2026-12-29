# Camera lens, 4 elements, 48.5 mm, f/5.6

- lens: US4634235A/embodiment-4-main-lens
- source: US4634235A
- example: Embodiment 4, main lens, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 48.5
- f_number: 5.6
- half_field_deg: 24
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Ricoh Company, Ltd. from the patent "Lens system capable of converting focal length
by addition of a lens". It has 4 elements with spherical surfaces only. The focal length is 48.5 mm
at f/5.6, with a half field of 24 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.896 | 4.87 | 1.744 / 44.87 | element 1 |
| 2 | 33.58 | 1.05 | air |  |
| 3 | -71.215 | 1.35 | 1.7618 / 26.91 | element 2 |
| 4 | 13.303 | 1.87 | air |  |
| 5 | 34.441 | 2.8 | 1.834 / 37.34 | element 3 |
| 6 | -18.337 | 0.46 | air |  |
| 7 | -17.438 | 1.44 | 1.72342 / 37.99 | element 4 |
| 8 | -50.004 | 37.078328 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 48.5 | mm | 0.194 | printed | lens table of Embodiment 4, main lens in text.md |
| bf | paraxial focus from the last surface of the table |  | 37.1 | mm | 0.148 | printed | lens table of Embodiment 4, main lens in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
