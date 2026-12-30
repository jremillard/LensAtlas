# Wide-angle lens, 10 elements, 3.97 mm, f/3.5

- lens: US12429669B2/example-5
- source: US12429669B2
- example: Example 5, in text.md
- type: wide-angle lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.97
- f_number: 3.5
- half_field_deg: 72
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Canon Kabushiki Kaisha from the patent "Stereoscopic optical system and image
pickup apparatus having the same". It has 10 elements with spherical surfaces only. The focal length
is 3.97 mm at f/3.5, with a half field of 72 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 12 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 72.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.676 | 1.5 | 2.001 / 29.1 | element 1 |
| 2 | 7.352 | 5.23 | air |  |
| 3 | 750.013 | 0.98 | 2.00069 / 25.5 | element 2 |
| 4 | 15.922 | 1.7 | air |  |
| 5 | infinity | 9.9 | 1.60311 / 60.6 |  |
| 6 | infinity | 2.61 | air |  |
| 7 | -37.532 | 1.54 | 1.51823 / 58.9 | element 3 |
| 8 | -11.282 | 2 | air |  |
| 9 | -16.12 | 0.5 | 1.91082 / 35.2 | element 4 |
| 10 | 6.48 | 2.28 | 1.80809 / 22.8 | element 5 |
| 11 | -20.068 | 2.05 | air |  |
| 12 | infinity | 4.01 | air | stop |
| 13 | infinity | 8.32 | 1.60311 / 60.6 |  |
| 14 | infinity | 1 | air |  |
| 15 | 12.083 | 4.04 | 1.51633 / 64.1 | element 6 |
| 16 | -20.607 | 1.16 | air |  |
| 17 | 36.247 | 4.18 | 1.497 / 81.6 | element 7 |
| 18 | -8.255 | 0.8 | 2.001 / 29.1 | element 8 |
| 19 | -22.198 | 0.5 | air |  |
| 20 | 16.406 | 0.8 | 1.95375 / 32.3 | element 9 |
| 21 | 7.2 | 4.1 | 1.497 / 81.6 | element 10 |
| 22 | 750.105 | 15.62 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.97 | mm | 0.0159 | printed | lens table of Example 5 in text.md |
| bf | paraxial focus from the last surface of the table |  | 15.62 | mm | 0.0625 | printed | lens table of Example 5 in text.md |
| ih | image height of the chief ray, magnitude | 72.0 deg | 4.85 | mm | 0.097 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
