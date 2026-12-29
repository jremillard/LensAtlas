# Camera lens, 4 elements, 100 mm, f/3.5

- lens: US4606615A/embodiment-3
- source: US4606615A
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 3.5
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nippon Kogaku K.K. from the patent "Behind stop lens". It has 4 elements with
spherical surfaces only. The focal length is 100 mm at f/3.5, with a half field of 30 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 7. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.8493 | 7.2464 | 1.74443 / 49.46 | element 1 |
| 2 | 69.513 | 2.7536 | air |  |
| 3 | -243.6638 | 3.1884 | 1.6727 / 32.16 | element 2 |
| 4 | 25.029 | 3.4783 | air |  |
| 5 | 63.313 | 7.5362 | 1.74443 / 49.46 | element 3 |
| 6 | -27.4261 | 2.3188 | 1.61025 / 56.66 | element 4 |
| 7 | -238.5099 | 79.504929 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 3 in text.md |
| f_element2 | focal length of element 2 in air |  | -33.6 | mm | 0.269 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the text gives a full angle of 60 degrees or more for the lenses of this invention, not for
  this table alone.
- Stop: the stop is behind the lens. The text prints no distance.
