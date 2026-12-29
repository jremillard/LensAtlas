# Camera lens, 5 elements, 10 mm, f/4.5

- lens: US5270863A/embodiment-1
- source: US5270863A
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- f_number: 4.5
- half_field_deg: 23
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 5 elements
with spherical surfaces only. The focal length is 10 mm at f/4.5, with a half field of 23 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 3 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -21.6988 | 1 | 1.72916 / 54.68 | element 1 |
| 2 | 24.6193 | 7.825 | air |  |
| 3 | infinity | 0.2 | air | stop |
| 4 | 18.9362 | 1.6 | 1.79952 / 42.24 | element 2 |
| 5 | -15.4573 | 0.2 | air |  |
| 6 | 6.2535 | 2.0241 | 1.57309 / 42.57 | element 3 |
| 7 | -13.5326 | 3.6175 | 1.80518 / 25.43 | element 4 |
| 8 | 4.4917 | 2.893 | air |  |
| 9 | 16.4934 | 2.8 | 1.48749 / 70.2 | element 5 |
| 10 | -8.7881 | 4.166 | air |  |
| 11 | infinity | 0.6 | 1.51633 / 64.15 |  |
| 12 | infinity | 1.143571 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 2, 8, 10 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
