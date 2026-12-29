# Reproduction lens, 6 elements, 100 mm, f/4.5

- lens: US5285319A/embodiment-2
- source: US5285319A
- example: Embodiment 2, in text.md
- type: reproduction lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4.5
- half_field_deg: 19.4
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by Ricoh Company, Ltd. from the patent "Scanner lens for reading". It has 6
elements with spherical surfaces only. The focal length is 100 mm at f/4.5, with a half field of
19.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 19.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.213 | 6.27 | 1.56873 / 63.2 | element 1 |
| 2 | 101.3 | 0.26 | air |  |
| 3 | 29.035 | 7.46 | 1.726 / 53.6 | element 2 |
| 4 | 141.335 | 1.91 | 1.65412 / 39.7 | element 3 |
| 5 | 20.107 | 25.52 | air |  |
| 6 | -22.125 | 1.91 | 1.65412 / 39.7 | element 4 |
| 7 | -496.525 | 6.82 | 1.726 / 53.6 | element 5 |
| 8 | -29.281 | 0.52 | air |  |
| 9 | -339.482 | 15.32 | 1.6516 / 58.5 | element 6 |
| 10 | -67.89 | 59.203708 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 2 in text.md |
| f_element1 | focal length of element 1 in air |  | 113 | mm | 0.904 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
