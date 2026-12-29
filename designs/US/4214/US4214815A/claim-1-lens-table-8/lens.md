# Camera lens, 6 elements, 1 mm, f/1.84

- lens: US4214815A/claim-1-lens-table-8
- source: US4214815A
- example: Claim 1 lens table 8, in text.md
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
| 1 | 0.9272 | 0.0689 | 1.713 / 53.9 | element 1 |
| 2 | 3.3721 | 0.0024 | air |  |
| 3 | 0.4119 | 0.0447 | 1.58144 / 40.7 | element 2 |
| 4 | 0.2803 | 0.0456 | air |  |
| 5 | 0.295 | 0.0864 | 1.67003 / 47.3 | element 3 |
| 6 | 0.3038 | 0.1816 | air |  |
| 7 | -0.3076 | 0.0194 | 1.71736 / 29.5 | element 4 |
| 8 | 2.4272 | 0.1214 | 1.6968 / 55.5 | element 5 |
| 9 | -0.38 | 0.0024 | air |  |
| 10 | -24.2718 | 0.0631 | 1.834 / 37.2 | element 6 |
| 11 | -0.8295 | 0.852151 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Claim 1 lens table 8 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.8518 | mm | 0.006 | printed | lens table of Claim 1 lens table 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
