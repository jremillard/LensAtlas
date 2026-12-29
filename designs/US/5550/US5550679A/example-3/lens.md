# Zoom projection lens, 8 elements, 104.43 mm, f/3.8

- lens: US5550679A/example-3
- source: US5550679A
- example: Example 3, in text.md
- type: zoom projection lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 104.43
- f_number: 3.8
- half_field_deg: 28.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by Canon Kabushiki Kaisha from the patent "Projection lens apparatus having a
plurality of lens groups to perform zooming". It has 8 elements with spherical surfaces only. The
focal length is 104.43 mm at f/3.8, with a half field of 28.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 157.88 | 3.9 | 1.51633 / 64.2 | element 1 |
| 2 | 49.5 | 33.53 | air |  |
| 3 | 549.66 | 3.1 | 1.65844 / 50.9 | element 2 |
| 4 | 76.47 | 4.81 | air |  |
| 5 | 65.45 | 5.97 | 1.80518 / 25.4 | element 3 |
| 6 | 110.57 | 47.03 | air |  |
| 7 | 131.88 | 7.13 | 1.70154 / 41.2 | element 4 |
| 8 | -161.17 | 30.31 | air |  |
| 9 | -48.44 | 2.5 | 1.80518 / 25.4 | element 5 |
| 10 | 921.44 | 12.16 | air |  |
| 11 | -180.91 | 9.42 | 1.62299 / 58.2 | element 6 |
| 12 | -50.47 | 0.2 | air |  |
| 13 | 636.66 | 6.88 | 1.62299 / 58.2 | element 7 |
| 14 | -144.51 | 0 | air |  |
| 15 | infinity | 198 | air | stop |
| 16 | 140 | 12 | 1.51633 / 64.2 | element 8 |
| 17 | infinity | 16.1505 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 104.43 | mm | 0.418 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 6, 14, 15 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
