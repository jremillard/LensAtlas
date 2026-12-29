# Camera lens, 6 elements, 1 mm, f/1.84

- lens: US4214815A/claim-1-lens-table-7
- source: US4214815A
- example: Claim 1 lens table 7, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.84
- half_field_deg: 28
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Konishiroku Photo Industry Co., Ltd. from the patent "Semi-wide angle objective
lens". It has 6 elements with spherical surfaces only. The focal length is 1 mm at f/1.84, with a
half field of 28 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.9963 | 0.0724 | 1.713 / 53.9 | element 1 |
| 2 | 3.9165 | 0.0024 | air |  |
| 3 | 0.4165 | 0.0458 | 1.58144 / 40.7 | element 2 |
| 4 | 0.2851 | 0.0531 | air |  |
| 5 | 0.3015 | 0.0965 | 1.67003 / 47.3 | element 3 |
| 6 | 0.3057 | 0.1978 | air |  |
| 7 | -0.3287 | 0.021 | 1.76182 / 26.6 | element 4 |
| 8 | 8.4698 | 0.1303 | 1.713 / 53.9 | element 5 |
| 9 | -0.3998 | 0.0024 | air |  |
| 10 | 11.3076 | 0.0724 | 1.834 / 37.2 | element 6 |
| 11 | -0.881 | 0.84439 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Claim 1 lens table 7 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.8443 | mm | 0.006 | printed | lens table of Claim 1 lens table 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
