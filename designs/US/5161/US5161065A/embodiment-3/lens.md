# Camera lens, 4 elements, 100 mm, f/4

- lens: US5161065A/embodiment-3
- source: US5161065A
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4
- half_field_deg: 36.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Behind stop wide angle lens system". It has 4
elements with spherical surfaces only. The focal length is 100 mm at f/4, with a half field of 36.8
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 7. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.74 | 3.82 | 1.54072 / 47.2 | element 1 |
| 2 | 24.809 | 9.72 | 1.7725 / 49.6 | element 2 |
| 3 | 46.397 | 4.51 | air |  |
| 4 | -92.655 | 3.47 | 1.72825 / 28.3 | element 3 |
| 5 | 31.467 | 0.9 | air |  |
| 6 | 42.608 | 12.5 | 1.834 / 37.3 | element 4 |
| 7 | -73.824 | 78.735562 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 78.72 | mm | 0.315 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the patent only says that it lies behind the last lens. It does not say at what distance, so
  surface 7 next to it is used.
