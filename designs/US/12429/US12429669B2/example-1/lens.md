# Wide-angle lens, 9 elements, 3.07 mm, f/3.5

- lens: US12429669B2/example-1
- source: US12429669B2
- example: Example 1, in text.md
- type: wide-angle lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.07
- f_number: 3.5
- half_field_deg: 93
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Canon Kabushiki Kaisha from the patent "Stereoscopic optical system and image
pickup apparatus having the same". It has 9 elements with spherical surfaces only. The focal length
is 3.07 mm at f/3.5, with a half field of 93 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 12 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 93.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.841 | 1.5 | 1.97852 / 31.8 | element 1 |
| 2 | 12.152 | 10.68 | air |  |
| 3 | 750.045 | 0.98 | 1.879 / 42 | element 2 |
| 4 | 11.02 | 20.94 | air |  |
| 5 | infinity | 10.1 | 2.00087 / 25.4 |  |
| 6 | infinity | 1.5 | air |  |
| 7 | -176.024 | 2.7 | 1.61323 / 37.8 | element 3 |
| 8 | -22.709 | 2.38 | air |  |
| 9 | 19.994 | 0.5 | 1.88604 / 41 | element 4 |
| 10 | 5.494 | 2.15 | 1.78146 / 25.9 | element 5 |
| 11 | 14.778 | 2.05 | air |  |
| 12 | infinity | 2.55 | air | stop |
| 13 | infinity | 10.44 | 2.00174 / 25.5 |  |
| 14 | infinity | 1 | air |  |
| 15 | 15.049 | 4.55 | 1.49438 / 88.5 | element 6 |
| 16 | -8.374 | 0.8 | 1.89998 / 38.7 | element 7 |
| 17 | -12.286 | 2.48 | air |  |
| 18 | 14.185 | 0.8 | 1.99681 / 29.5 | element 8 |
| 19 | 7.624 | 4.03 | 1.49552 / 88.1 | element 9 |
| 20 | 750 | 17.46 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.07 | mm | 0.0123 | printed | lens table of Example 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 17.46 | mm | 0.0698 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
