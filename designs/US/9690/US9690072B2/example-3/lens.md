# Camera lens, 9 elements, 25.01 mm, f/1.81

- lens: US9690072B2/example-3
- source: US9690072B2
- example: Example 3, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 25.01
- f_number: 1.81
- half_field_deg: 17.75
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Ricoh Company, Ltd. from the patent "Image forming lens and image capturing
device". It has 9 elements with spherical surfaces only. The focal length is 25.01 mm at f/1.81,
with a half field of 17.75 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.75 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 149.992 | 1.48 | 1.57501 / 41.5 | element 1 |
| 2 | 19.155 | 6.33 | air |  |
| 3 | 31.756 | 4.34 | 1.83481 / 42.72 | element 2 |
| 4 | -48.414 | 0.2 | air |  |
| 5 | 17.517 | 3.08 | 1.83481 / 42.72 | element 3 |
| 6 | 32.837 | 1.43 | air |  |
| 7 | 233.63 | 3.55 | 1.68893 / 31.07 | element 4 |
| 8 | 12.615 | 3 | air |  |
| 9 | infinity | 3.78 | air | stop |
| 10 | -27.147 | 3.3 | 1.78472 / 25.68 | element 5 |
| 11 | 27.147 | 7.61 | 1.804 / 46.58 | element 6 |
| 12 | -24.885 | 0.2 | air |  |
| 13 | 36.657 | 3.34 | 1.83481 / 42.72 | element 7 |
| 14 | -124.331 | 2.5 | air |  |
| 15 | 81.208 | 1.25 | 1.69895 / 30.13 | element 8 |
| 16 | 17.217 | 1.27 | air |  |
| 17 | 20.924 | 3.91 | 1.83481 / 42.72 | element 9 |
| 18 | 117.559 | 10.75 | air |  |
| 19 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 20 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 25.01 | mm | 0.1 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
