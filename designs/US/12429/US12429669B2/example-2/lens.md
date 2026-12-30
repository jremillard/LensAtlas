# Wide-angle lens, 9 elements, 3.97 mm, f/3.5

- lens: US12429669B2/example-2
- source: US12429669B2
- example: Example 2, in text.md
- type: wide-angle lens
- elements: 9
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
pickup apparatus having the same". It has 9 elements with spherical surfaces only. The focal length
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
| 1 | 36.663 | 1.5 | 1.6779 / 55.3 | element 1 |
| 2 | 10.546 | 9.15 | air |  |
| 3 | 750.003 | 0.98 | 1.8515 / 40.8 | element 2 |
| 4 | 14.455 | 21.97 | air |  |
| 5 | infinity | 10.1 | 1.60311 / 60.6 |  |
| 6 | infinity | 1.05 | air |  |
| 7 | -135.559 | 2.68 | 1.6398 / 34.5 | element 3 |
| 8 | -24.31 | 2.92 | air |  |
| 9 | 24.55 | 0.5 | 1.8515 / 40.8 | element 4 |
| 10 | 6.589 | 2.25 | 1.69895 / 30.1 | element 5 |
| 11 | 25.425 | 2.05 | air |  |
| 12 | infinity | 2.55 | air | stop |
| 13 | infinity | 10.1 | 1.60311 / 60.6 |  |
| 14 | infinity | 1 | air |  |
| 15 | 16.458 | 4.75 | 1.497 / 81.6 | element 6 |
| 16 | -9.533 | 0.8 | 1.90043 / 37.4 | element 7 |
| 17 | -13.785 | 1.2 | air |  |
| 18 | 17.501 | 0.8 | 1.95375 / 32.3 | element 8 |
| 19 | 8.34 | 3.37 | 1.497 / 81.6 | element 9 |
| 20 | 750.003 | 19.88 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.97 | mm | 0.0159 | printed | lens table of Example 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 19.88 | mm | 0.0795 | printed | lens table of Example 2 in text.md |
| ih | image height of the chief ray, magnitude | 72.0 deg | 4.85 | mm | 0.097 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
