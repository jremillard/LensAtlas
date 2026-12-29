# Camera lens, 4 elements, 100 mm, f/3.5

- lens: US5113288A/embodiment-17
- source: US5113288A
- example: Table 17 (Seventeenth Embodiment), in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 3.5
- half_field_deg: 37.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Behind stop wide angle lens system". It has 4
elements with spherical surfaces only. The focal length is 100 mm at f/3.5, with a half field of
37.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 8. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 82.173 | 5.59 | 1.5168 / 64.1 | element 1 |
| 2 | 42.606 | 34.96 | air |  |
| 3 | 43.293 | 24.47 | 1.7481 / 52.3 | element 2 |
| 4 | 163.34 | 4.2 | air |  |
| 5 | -80.769 | 5.24 | 1.6727 / 32.2 | element 3 |
| 6 | 40.774 | 1.4 | air |  |
| 7 | 66.41 | 9.44 | 1.77279 / 49.4 | element 4 |
| 8 | -62.305 | 94.097219 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Table 17 (Seventeenth Embodiment) in text.md |
| bf | paraxial focus from the last surface of the table |  | 94.1 | mm | 0.376 | printed | lens table of Table 17 (Seventeenth Embodiment) in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the patent only says that it lies behind the last lens. It does not say at what distance, so
  surface 8 next to it is used.
