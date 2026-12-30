# Camera lens, 7 elements, 100 mm, f/2.8

- lens: US4143945A/example-i
- source: US4143945A
- example: Example I, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Small retro-focus wide angle
photographic lens system". It has 7 elements with spherical surfaces only. The focal length is 100
mm at f/2.8, with a half field of 37.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 143.59 | 4.28 | 1.49782 / 66.8 | element 1 |
| 2 | 68.16 | 4.98 | air |  |
| 3 | 84.19 | 11.72 | 1.6935 / 50.8 | element 2 |
| 4 | 774.17 | 0.35 | air |  |
| 5 | 207.28 | 4.21 | 1.60311 / 60.7 | element 3 |
| 6 | 33.88 | 30 | air |  |
| 7 | 88.03 | 22.81 | 1.8044 / 39.6 | element 4 |
| 8 | -167.97 | 10.88 | air |  |
| 9 | -147.36 | 8.14 | 1.80518 / 25.4 | element 5 |
| 10 | 104.93 | 5.16 | air |  |
| 11 | -278.94 | 10.81 | 1.497 / 81.3 | element 6 |
| 12 | -47.19 | 0.35 | air |  |
| 13 | -529.61 | 8.74 | 1.64 / 60.2 | element 7 |
| 14 | -97.85 | 129.134104 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example I in text.md |
| bf | paraxial focus from the last surface of the table |  | 129.14 | mm | 0.517 | printed | lens table of Example I in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
