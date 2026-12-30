# Camera lens, 7 elements, 5.35 mm, f/1.89

- lens: US9810885B2/example-4
- source: US9810885B2
- example: Example 4, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.35
- f_number: 1.89
- half_field_deg: 29.23
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by RICOH COMPANY, LTD. from the patent "Imaging-optical system, stereo camera
apparatus, and in-vehicle camera apparatus". It has 7 elements with spherical surfaces only. The
focal length is 5.35 mm at f/1.89, with a half field of 29.23 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.23 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.672 | 2.259 | 1.762 / 40.1 | element 1 |
| 2 | 30.853 | 0.1 | air |  |
| 3 | 5.617 | 1.963 | 1.816 / 46.62 | element 2 |
| 4 | 2.171 | 1.065 | air |  |
| 5 | 10.828 | 2.859 | 1.80518 / 25.42 | element 3 |
| 6 | 17.421 | 0.1 | air |  |
| 7 | infinity | 0.199 | air | stop |
| 8 | -7.377 | 0.8 | 1.80518 / 25.42 | element 4 |
| 9 | 5.47 | 1.711 | 1.6516 / 58.55 | element 5 |
| 10 | -4.249 | 0.351 | air |  |
| 11 | -12.266 | 1.38 | 1.7725 / 49.6 | element 6 |
| 12 | -6.301 | 0.1 | air |  |
| 13 | 11.749 | 1.885 | 1.6779 / 55.34 | element 7 |
| 14 | -10.933 | 3.529 | air |  |
| 15 | infinity | 1.541 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.1 | air |  |
| 17 | infinity | 0.4 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.222935 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.35 | mm | 0.0214 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
