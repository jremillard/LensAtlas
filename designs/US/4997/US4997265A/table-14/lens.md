# Reproduction lens, 6 elements, 168.48 mm, f/6

- lens: US4997265A/table-14
- source: US4997265A
- example: Table 14, in text.md
- type: reproduction lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 168.48
- f_number: 6
- half_field_deg: 16.4
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by Ricoh Company, Ltd. from the patent "Zoom lens for variable power copying
apparatus". It has 6 elements with spherical surfaces only. The focal length is 168.48 mm at f/6,
with a half field of 16.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 7 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 16.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -59.782 | 3.309 | 1.59551 / 39.2 | element 1 |
| 2 | 1897.085 | 3.942 | air |  |
| 3 | 161.802 | 12.468 | 1.67003 / 47.2 | element 2 |
| 4 | -61.707 | 7.622 | air |  |
| 5 | -42.215 | 8.001 | 1.78472 / 25.7 | element 3 |
| 6 | -53.865 | 0.503 | air |  |
| 7 | infinity | 0.503 | air | stop |
| 8 | 53.865 | 8.001 | 1.78472 / 25.7 | element 4 |
| 9 | 42.215 | 8.909 | air |  |
| 10 | 61.707 | 12.468 | 1.67003 / 47.2 | element 5 |
| 11 | -161.802 | 2.655 | air |  |
| 12 | -1897.085 | 3.309 | 1.59551 / 39.2 | element 6 |
| 13 | 59.782 | 148.263501 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 168.48 | mm | 0.674 | printed | lens table of Table 14 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 2, 4, 9, 11 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
