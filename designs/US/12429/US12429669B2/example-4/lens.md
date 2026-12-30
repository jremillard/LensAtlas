# Wide-angle lens, 10 elements, 2.95 mm, f/4

- lens: US12429669B2/example-4
- source: US12429669B2
- example: Example 4, in text.md
- type: wide-angle lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.95
- f_number: 4
- half_field_deg: 72
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Canon Kabushiki Kaisha from the patent "Stereoscopic optical system and image
pickup apparatus having the same". It has 10 elements with spherical surfaces only. The focal length
is 2.95 mm at f/4, with a half field of 72 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 14 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 72.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.852 | 1.5 | 1.6779 / 55.3 | element 1 |
| 2 | 10.15 | 7.75 | air |  |
| 3 | 94.571 | 0.98 | 1.95375 / 32.3 | element 2 |
| 4 | 13.924 | 23.23 | air |  |
| 5 | infinity | 9.58 | 2.00069 / 25.5 |  |
| 6 | infinity | 5.31 | air |  |
| 7 | -749.999 | 1.4 | 1.56732 / 42.8 | element 3 |
| 8 | -29.597 | 2 | air |  |
| 9 | 19.516 | 0.5 | 1.8515 / 40.8 | element 4 |
| 10 | 4.83 | 1.62 | 1.7552 / 27.5 | element 5 |
| 11 | 11.726 | 0.87 | air |  |
| 12 | -12.07 | 1.38 | 1.62004 / 36.3 | element 6 |
| 13 | -9.839 | 2 | air |  |
| 14 | infinity | 2.45 | air | stop |
| 15 | infinity | 6.04 | 2.00069 / 25.5 |  |
| 16 | infinity | 3.81 | air |  |
| 17 | 13.248 | 4.86 | 1.497 / 81.5 | element 7 |
| 18 | -8.191 | 0.8 | 1.90043 / 37.4 | element 8 |
| 19 | -12.068 | 3.16 | air |  |
| 20 | 17.035 | 0.8 | 1.91082 / 35.2 | element 9 |
| 21 | 6.351 | 3.7 | 1.55032 / 75.5 | element 10 |
| 22 | 750.014 | 15.86 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.95 | mm | 0.0118 | printed | lens table of Example 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 15.86 | mm | 0.0634 | printed | lens table of Example 4 in text.md |
| ih | image height of the chief ray, magnitude | 72.0 deg | 3.6 | mm | 0.072 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
