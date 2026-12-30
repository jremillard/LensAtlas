# Camera lens, 6 elements, 1 mm, f/2

- lens: US4277149A/embodiment-2
- source: US4277149A
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2
- half_field_deg: 25.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Modified gauss type lens system".
It has 6 elements with spherical surfaces only. The focal length is 1 mm at f/2, with a half field
of 25.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.8194 | 0.062 | 1.7495 / 50.1 | element 1 |
| 2 | 11.497 | 0.0022 | air |  |
| 3 | 0.427 | 0.05395 | 1.7495 / 50.1 | element 2 |
| 4 | 0.6683 | 0.04959 | air |  |
| 5 | 1.8047 | 0.0206 | 1.683 / 31.5 | element 3 |
| 6 | 0.342 | 0.19889 | air |  |
| 7 | -0.2893 | 0.0185 | 1.5927 / 35.3 | element 4 |
| 8 | -2.0776 | 0.08909 | 1.7495 / 50.1 | element 5 |
| 9 | -0.4045 | 0.0023 | air |  |
| 10 | -14.3765 | 0.0595 | 1.6968 / 55.5 | element 6 |
| 11 | -0.6925 | 0.802114 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.802 | mm | 0.006 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
