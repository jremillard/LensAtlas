# Telephoto lens, 10 elements, 1 mm, f/4

- lens: US6445511B1/embodiment-3
- source: US6445511B1
- example: Embodiment 3, in text.md
- type: telephoto lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 4
- half_field_deg: 9.5
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Fuji Photo Optical Co., Ltd. from the patent "Inner-focus-type lens". It has 10
elements with spherical surfaces only. The focal length is 1 mm at f/4, with a half field of 9.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.3784 | 0.05211 | 1.48749 / 70.2 | element 1 |
| 2 | -7.9197 | 0.00218 | air |  |
| 3 | 0.2384 | 0.06301 | 1.497 / 81.6 | element 2 |
| 4 | -4.3965 | 0.01516 | 1.65412 / 39.7 | element 3 |
| 5 | 0.4633 | 0.00095 | air |  |
| 6 | 0.1977 | 0.03477 | 1.58144 / 40.7 | element 4 |
| 7 | 0.1347 | 0.05212 | air |  |
| 8 | 1.2778 | 0.02369 | 1.80518 / 25.4 | element 5 |
| 9 | -0.8199 | 0.01421 | 1.816 / 46.6 | element 6 |
| 10 | 0.3148 | 0.10896 | air |  |
| 11 | infinity | 0.06083 | air | stop |
| 12 | -0.3859 | 0.02762 | 1.71736 / 29.5 | element 7 |
| 13 | 0.3859 | 0.03463 | 1.804 / 46.6 | element 8 |
| 14 | -0.7449 | 0.02951 | air |  |
| 15 | 0.905 | 0.02823 | 1.80518 / 25.4 | element 9 |
| 16 | 0.3313 | 0.04737 | 1.74 / 28.3 | element 10 |
| 17 | -0.7742 | 0.4594 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The spaces are those for an object at infinity. For an object at 8.5 m the patent prints 0.11679
  and 0.04429 mm behind surfaces 7 and 10.
