# Camera lens, 4 elements, 100 mm, f/3.5

- lens: US5113288A/embodiment-4
- source: US5113288A
- example: Embodiment 4, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 3.5
- half_field_deg: 37.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Behind stop wide angle lens system". It has 4
elements with spherical surfaces only. The focal length is 100 mm at f/3.5, with a half field of
37.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 8. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 97.0464 | 6.9932 | 1.51742 / 52.16 | element 1 |
| 2 | 43.5488 | 40.2109 | air |  |
| 3 | 52.7053 | 34.966 | 1.8042 / 46.54 | element 2 |
| 4 | 269.3775 | 3.8463 | air |  |
| 5 | -108.8345 | 5.2449 | 1.72825 / 28.31 | element 3 |
| 6 | 46.7265 | 1.3986 | air |  |
| 7 | 77.3759 | 10.4898 | 1.84042 / 43.3 | element 4 |
| 8 | -72.8707 | 96.14547 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 96.146 | mm | 0.385 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the patent only says that it lies behind the last lens. It does not say at what distance, so
  surface 8 next to it is used.
