# Camera lens, 7 elements, 35 mm, f/2.8

- lens: US5528428A/embodiment-6
- source: US5528428A
- example: Embodiment 6, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 35
- f_number: 2.8
- half_field_deg: 31.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Compact wide-angle objective lens". It has 7
elements with spherical surfaces only. The focal length is 35 mm at f/2.8, with a half field of 31.2
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 2.875 behind surface 5, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.14 | 1.4 | 1.5168 / 64.1 | element 1 |
| 2 | 9.852 | 2.6 | air |  |
| 3 | 13.541 | 4.2 | 1.79668 / 45.4 | element 2 |
| 4 | -1960.755 | 1.2 | 1.6727 / 32.1 | element 3 |
| 5 | 16.374 | 5.75 | air |  |
| 6 | 38.906 | 4.2 | 1.79668 / 45.4 | element 4 |
| 7 | -9.9 | 1.2 | 1.6727 / 32.1 | element 5 |
| 8 | 39.474 | 1.4 | air |  |
| 9 | -56.315 | 3 | 1.7495 / 35.2 | element 6 |
| 10 | -15.623 | 2.3 | air |  |
| 11 | -10.487 | 1.4 | 1.53172 / 49.1 | element 7 |
| 12 | -22.411 | 20.87 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35 | mm | 0.14 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts it between the second and the third lens component.
