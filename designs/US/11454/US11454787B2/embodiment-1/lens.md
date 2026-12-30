# Camera lens, 8 elements, 7.7 mm, f/1

- lens: US11454787B2/embodiment-1
- source: US11454787B2
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.7
- f_number: 1
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens including eight
lenses of +−+−−−+− refractive powers". It has 8 elements with spherical surfaces only. The focal
length is 7.7 mm at f/1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.33 | 0.343 | 1.545 / 55.81 | element 1 |
| 2 | 3.808 | 0.413 | air |  |
| 3 | 7.069 | 0.232 | 1.6701 / 19.39 | element 2 |
| 4 | 6.894 | 0.026 | air |  |
| 5 | 7.323 | 0.937 | 1.545 / 55.81 | element 3 |
| 6 | -11.316 | 0.154 | air |  |
| 7 | 15.286 | 0.26 | 1.6701 / 19.39 | element 4 |
| 8 | 8.561 | 1.003 | air |  |
| 9 | 39.752 | 0.27 | 1.661 / 20.53 | element 5 |
| 10 | 27.935 | 0.473 | air |  |
| 11 | 7.034 | 0.573 | 1.661 / 20.53 | element 6 |
| 12 | 4.724 | 0.604 | air |  |
| 13 | 3.514 | 1.09 | 1.545 / 55.81 | element 7 |
| 14 | 15.918 | 1.746 | air |  |
| 15 | -4.432 | 0.688 | 1.545 / 55.81 | element 8 |
| 16 | 14.484 | 0.384 | air |  |
| 17 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 18 | infinity | 0.233 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.7 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
