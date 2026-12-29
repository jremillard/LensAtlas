# Camera lens, 4 elements, 1 mm, f/3.5

- lens: US4192579A/embodiment-7
- source: US4192579A
- example: Embodiment 7, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.5
- half_field_deg: 32.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Company Limited from the patent "Behind-stop type lens system for
photographic cameras". It has 4 elements with spherical surfaces only. The focal length is 1 mm at
f/3.5, with a half field of 32.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 7. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.2669 | 0.0703 | 1.7432 / 49.41 | element 1 |
| 2 | 0.646 | 0.0216 | air |  |
| 3 | -2.4561 | 0.0397 | 1.64769 / 33.8 | element 2 |
| 4 | 0.2468 | 0.0303 | air |  |
| 5 | 0.5589 | 0.0731 | 1.713 / 53.89 | element 3 |
| 6 | -0.3148 | 0.0213 | 1.51823 / 58.96 | element 4 |
| 7 | -12.9131 | 0.797118 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 7 in text.md |
| f_element1 | focal length of element 1 in air |  | 0.567 | mm | 0.006 | printed | lens table of Embodiment 7 in text.md |
| f_element2 | focal length of element 2 in air |  | -0.344 | mm | 0.006 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the patent is about lenses with the stop behind the last surface. Its distance is not
  printed.
