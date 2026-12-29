# Camera lens, 4 elements, 100 mm, f/4

- lens: US5113288A/embodiment-10
- source: US5113288A
- example: Embodiment 10, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4
- half_field_deg: 45.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Behind stop wide angle lens system". It has 4
elements with spherical surfaces only. The focal length is 100 mm at f/4, with a half field of 45.6
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 8. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 90.2996 | 7.4418 | 1.6172 / 53.95 | element 1 |
| 2 | 43.0579 | 41.3952 | air |  |
| 3 | 49.3002 | 29.3022 | 1.78797 / 47.53 | element 2 |
| 4 | 262.1662 | 4.8837 | air |  |
| 5 | -138.3203 | 6.0465 | 1.72825 / 28.34 | element 3 |
| 6 | 43.6282 | 1.1628 | air |  |
| 7 | 71.4285 | 10.6976 | 1.835 / 42.97 | element 4 |
| 8 | -82.6741 | 99.446314 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 10 in text.md |
| bf | paraxial focus from the last surface of the table |  | 99.446 | mm | 0.398 | printed | lens table of Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the patent only says that it lies behind the last lens. It does not say at what distance, so
  surface 8 next to it is used.
