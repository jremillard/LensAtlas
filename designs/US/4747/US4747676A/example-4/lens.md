# Camera lens, 7 elements, 100 mm, f/2.8

- lens: US4747676A/example-4
- source: US4747676A
- example: Example 4, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 30.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asashi Kogaku Kogyo Kabushiki Kaisha from the patent "Wide-angle seven-element lens
system". It has 7 elements with spherical surfaces only. The focal length is 100 mm at f/2.8, with a
half field of 30.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.934 | 4.19 | 1.713 / 53.8 | element 1 |
| 2 | 42.214 | 35.35 | air |  |
| 3 | -74.792 | 4.97 | 1.80518 / 25.4 | element 2 |
| 4 | -307.031 | 1.31 | air |  |
| 5 | -2728.818 | 12.63 | 1.7725 / 49.7 | element 3 |
| 6 | -83.032 | 0.39 | air |  |
| 7 | 62.031 | 11.77 | 1.69895 / 30.1 | element 4 |
| 8 | 362.773 | 24.47 | air |  |
| 9 | -259.213 | 9.16 | 1.80518 / 25.4 | element 5 |
| 10 | 60.923 | 3.06 | air |  |
| 11 | 216.224 | 6.8 | 1.7725 / 49.7 | element 6 |
| 12 | -73.142 | 0.26 | air |  |
| 13 | 44.173 | 7.19 | 1.6779 / 55.3 | element 7 |
| 14 | 46.649 | 102.740778 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 4 in text.md |
| f_element1 | focal length of element 1 in air |  | -138.1 | mm | 1.1 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
