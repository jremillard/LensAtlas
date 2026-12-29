# Camera lens, 6 elements, 1 mm, f/1.84

- lens: US4214815A/embodiment-4
- source: US4214815A
- example: Embodiment 4, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.84
- half_field_deg: 28
- wavelength_um: 0.5461
- reading: program

## Description

A camera lens by Konishiroku Photo Industry Co., Ltd. from the patent "Semi-wide angle objective
lens". It has 6 elements with spherical surfaces only. The focal length is 1 mm at f/1.84, with a
half field of 28 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.9841 | 0.07 | 1.713 / 53.9 | element 1 |
| 2 | 3.883 | 0.0024 | air |  |
| 3 | 0.4285 | 0.0459 | 1.57845 / 41.5 | element 2 |
| 4 | 0.2865 | 0.0483 | air |  |
| 5 | 0.3048 | 0.0954 | 1.67003 / 47.3 | element 3 |
| 6 | 0.3198 | 0.1981 | air |  |
| 7 | -0.329 | 0.0205 | 1.7618 / 27.1 | element 4 |
| 8 | 11.5942 | 0.0024 | air |  |
| 9 | 24.1546 | 0.1292 | 1.713 / 53.9 | element 5 |
| 10 | -0.3871 | 0.0024 | air |  |
| 11 | 5.6763 | 0.0628 | 1.834 / 37.2 | element 6 |
| 12 | -1.036 | 0.84309 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| f_element2 | focal length of element 2 in air |  | -1.695 | mm | 0.0136 | printed | lens table of Embodiment 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.8434 | mm | 0.006 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
