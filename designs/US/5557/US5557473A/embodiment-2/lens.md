# Camera lens, 6 elements, 28.6 mm, f/2.86

- lens: US5557473A/embodiment-2
- source: US5557473A
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.6
- f_number: 2.86
- half_field_deg: 37.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Wide angle lens". It has 6 elements with
spherical surfaces only. The focal length is 28.6 mm at f/2.86, with a half field of 37.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 143.818 | 3 | 1.57501 / 41.4 | element 1 |
| 2 | -682.265 | 0.2 | air |  |
| 3 | 53.361 | 2 | 1.6968 / 55.6 | element 2 |
| 4 | 14.562 | 19.49 | air |  |
| 5 | infinity | 1.6 | air |  |
| 6 | 24.471 | 10.2 | 1.744 / 45.1 | element 3 |
| 7 | -48.509 | 1.5 | air |  |
| 8 | infinity | 3.5 | air |  |
| 9 | -22.306 | 2.4 | 1.7847 / 26.1 | element 4 |
| 10 | 34.717 | 1.15 | air |  |
| 11 | -69.907 | 2.2 | 1.6968 / 55.6 | element 5 |
| 12 | -20.29 | 0.1 | air |  |
| 13 | 82.166 | 2.6 | 1.7335 / 51.1 | element 6 |
| 14 | -47.883 | 38.07 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.6 | mm | 0.114 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
