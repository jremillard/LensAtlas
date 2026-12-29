# Camera lens, 4 elements, 100 mm, f/2.87

- lens: US5113288A/embodiment-8
- source: US5113288A
- example: Embodiment 8, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.87
- half_field_deg: 36.95
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Behind stop wide angle lens system". It has 4
elements with spherical surfaces only. The focal length is 100 mm at f/2.87, with a half field of
36.95 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 8. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.95 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 95.6928 | 6.9443 | 1.50137 / 56.46 | element 1 |
| 2 | 46.8382 | 46.8743 | air |  |
| 3 | 51.2823 | 31.2496 | 1.80411 / 46.43 | element 2 |
| 4 | 206.5555 | 4.1666 | air |  |
| 5 | -99.425 | 5.2083 | 1.72825 / 28.34 | element 3 |
| 6 | 45.6449 | 1.5278 | air |  |
| 7 | 75.5805 | 10.4165 | 1.84042 / 43.3 | element 4 |
| 8 | -72.3744 | 95.019715 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 8 in text.md |
| bf | paraxial focus from the last surface of the table |  | 95.02 | mm | 0.38 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the patent only says that it lies behind the last lens. It does not say at what distance, so
  surface 8 next to it is used.
