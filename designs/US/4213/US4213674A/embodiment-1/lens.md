# Camera lens, 4 elements, 1 mm, f/2.8

- lens: US4213674A/embodiment-1
- source: US4213674A
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.8
- half_field_deg: 26
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Tessar form photographic lens". It has 4
elements with spherical surfaces only. The focal length is 1 mm at f/2.8, with a half field of 26
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 26.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.379 | 0.1076 | 1.7725 / 49.6 | element 1 |
| 2 | 0.9844 | 0.07974 | air |  |
| 3 | -1.0233 | 0.02239 | 1.72825 / 28.5 | element 2 |
| 4 | 0.34765 | 0.03144 | air |  |
| 5 | 1.77096 | 0.02239 | 1.50137 / 56.4 | element 3 |
| 6 | 0.3751 | 0.11261 | 1.7859 / 44.2 | element 4 |
| 7 | -0.644 | 0.788899 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.78886 | mm | 0.006 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The diaphragm is behind the last lens. The patent does not print the distance, so the last surface
  is taken.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
