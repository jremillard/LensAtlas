# Camera lens, 5 elements, 8.3 mm, f/2

- lens: US7746572B2/example-5
- source: US7746572B2
- example: Example 5, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.3
- f_number: 2
- half_field_deg: 30.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujinon Corporation from the patent "Imaging lens and image pickup apparatus". It
has 5 elements with spherical surfaces only. The focal length is 8.3 mm at f/2, with a half field of
30.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.29 | 1.5 | 1.7725 / 49.6 | element 1 |
| 2 | 4.54 | 0.84 | air |  |
| 3 | 9.4 | 6.9 | 1.755 / 52.3 | element 2 |
| 4 | 29.65 | 1.5 | air |  |
| 5 | infinity | 0.8 | air | stop |
| 6 | -10.66 | 2 | 1.8348 / 42.7 | element 3 |
| 7 | -6.19 | 0.1 | air |  |
| 8 | 11.09 | 3.91 | 1.7725 / 49.6 | element 4 |
| 9 | -6.52 | 0.8 | 1.8467 / 23.8 | element 5 |
| 10 | 135.4 | 9.07 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.3 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| bf | paraxial focus from the last surface of the table |  | 9.07 | mm | 0.0363 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
