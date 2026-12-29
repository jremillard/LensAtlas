# Camera lens, 6 elements, 1 mm

- lens: US4214815A/embodiment-5
- source: US4214815A
- example: Embodiment 5, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: not given
- half_field_deg: 28
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Konishiroku Photo Industry Co., Ltd. from the patent "Semi-wide angle objective
lens". It has 6 elements with spherical surfaces only. The focal length is 1 mm, with a half field
of 28 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 28.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.9814 | 0.0685 | 1.713 / 53.9 | element 1 |
| 2 | 3.709 | 0.0024 | air |  |
| 3 | 0.4053 | 0.0434 | 1.58144 / 40.7 | element 2 |
| 4 | 0.2796 | 0.0454 | air |  |
| 5 | 0.2961 | 0.0869 | 1.67003 / 47.3 | element 3 |
| 6 | 0.3076 | 0.1834 | air |  |
| 7 | -0.3132 | 0.0193 | 1.72825 / 28.5 | element 4 |
| 8 | 4.0871 | 0.0014 | air |  |
| 9 | 4.4515 | 0.1219 | 1.6968 / 55.5 | element 5 |
| 10 | -0.3747 | 0.0024 | air |  |
| 11 | 16.6489 | 0.0639 | 1.834 / 37.2 | element 6 |
| 12 | -0.9391 | 0.85435 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 5 in text.md |
| f_element2 | focal length of element 2 in air |  | -1.776 | mm | 0.0142 | printed | lens table of Embodiment 5 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.8538 | mm | 0.006 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
