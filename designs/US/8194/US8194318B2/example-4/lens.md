# Telescope objective, 7 elements

- lens: US8194318B2/example-4
- source: US8194318B2
- example: Example 4, in text.md
- type: telescope objective
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A telescope objective by Nikon Vision Co., Ltd. from the patent "Telescope optical system". It has 7
elements with spherical surfaces only. The patent prints no focal length; the table gives 420 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2120.571 | 3.5 | 1.74443 / 49.5 | element 1 |
| 2 | 131.6 | 9 | 1.49782 / 82.5 | element 2 |
| 3 | -281.039 | 0.5 | air |  |
| 4 | 122.96 | 7.5 | 1.49782 / 82.5 | element 3 |
| 5 | 2723.58 | 134.954 | air |  |
| 6 | -135.38 | 4 | 1.72825 / 28.3 | element 4 |
| 7 | -43.874 | 2 | 1.62374 / 47.1 | element 5 |
| 8 | 90.1 | 27.594 | air |  |
| 9 | 99.35 | 4.5 | 1.51823 / 58.9 | element 6 |
| 10 | -82.48 | 2 | 1.64769 / 33.9 | element 7 |
| 11 | -310.75 | 24.114 | air |  |
| 12 | infinity | 57.37 | 1.5168 / 64.1 |  |
| 13 | infinity | 2 | air |  |
| 14 | infinity | 107.72 | 1.5168 / 64.1 |  |
| 15 | infinity | 3 | air |  |
| 16 | infinity | 3 | 1.5168 / 64.1 |  |
| 17 | infinity | 31.4 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 31.4 | mm | 8.4 | printed | last thickness of the lens table in text.md |
| f_g1 | focal length of surfaces 1 to 5 |  | 240 | mm | 0.4 | printed | focal length data under the table in text.md |
| f_g2 | focal length of surfaces 6 to 8 |  | -100 | mm | 0.4 | printed | focal length data under the table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- This is the objective of a telescope with the plates of its erecting prism. The eyepiece is not in
  the patent.
- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 420 mm follows from the table.
