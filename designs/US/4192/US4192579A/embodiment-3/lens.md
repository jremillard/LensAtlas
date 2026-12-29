# Camera lens, 4 elements, 1 mm, f/3.5

- lens: US4192579A/embodiment-3
- source: US4192579A
- example: Embodiment 3, in text.md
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
| 1 | 0.2754 | 0.0664 | 1.757 / 47.87 | element 1 |
| 2 | 0.6949 | 0.0268 | air |  |
| 3 | -2.4583 | 0.0379 | 1.6668 / 33.04 | element 2 |
| 4 | 0.259 | 0.0331 | air |  |
| 5 | 0.6218 | 0.0778 | 1.735 / 49.82 | element 3 |
| 6 | -0.3202 | 0.0248 | 1.5407 / 47.2 | element 4 |
| 7 | -5.651 | 0.797253 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| f_element1 | focal length of element 1 in air |  | 0.564 | mm | 0.006 | printed | lens table of Embodiment 3 in text.md |
| f_element2 | focal length of element 2 in air |  | -0.349 | mm | 0.006 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the patent is about lenses with the stop behind the last surface. Its distance is not
  printed.
