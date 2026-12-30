# Camera lens, 8 elements, 5.35 mm, f/1.89

- lens: US9810885B2/example-3
- source: US9810885B2
- example: Example 3, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.35
- f_number: 1.89
- half_field_deg: 29.27
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by RICOH COMPANY, LTD. from the patent "Imaging-optical system, stereo camera
apparatus, and in-vehicle camera apparatus". It has 8 elements with spherical surfaces only. The
focal length is 5.35 mm at f/1.89, with a half field of 29.27 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.27 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.125 | 2.4 | 1.762 / 40.1 | element 1 |
| 2 | 26.643 | 0.1 | air |  |
| 3 | 5.947 | 2 | 1.816 / 46.62 | element 2 |
| 4 | 2.169 | 1.148 | air |  |
| 5 | 19.063 | 3.2 | 1.92286 / 18.9 | element 3 |
| 6 | 57.495 | 0.1 | air |  |
| 7 | infinity | 0.211 | air | stop |
| 8 | -7.276 | 0.921 | 1.80809 / 22.76 | element 4 |
| 9 | 6.591 | 1.748 | 1.6968 / 55.53 | element 5 |
| 10 | -4.419 | 0.316 | air |  |
| 11 | -31.183 | 1.531 | 1.762 / 40.1 | element 6 |
| 12 | -6.022 | 0.8 | 1.5927 / 35.31 | element 7 |
| 13 | -8.095 | 0.1 | air |  |
| 14 | 12.358 | 1.8 | 1.6779 / 55.34 | element 8 |
| 15 | -19.778 | 3.395 | air |  |
| 16 | infinity | 1.541 | 1.51633 / 64.14 |  |
| 17 | infinity | 0.1 | air |  |
| 18 | infinity | 0.4 | 1.51633 / 64.14 |  |
| 19 | infinity | 0.220445 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.35 | mm | 0.0214 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
