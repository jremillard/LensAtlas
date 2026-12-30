# Wide-angle lens, 11 elements, 2.97 mm, f/2.91

- lens: US12429669B2/example-3
- source: US12429669B2
- example: Example 3, in text.md
- type: wide-angle lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.97
- f_number: 2.91
- half_field_deg: 90.05
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Canon Kabushiki Kaisha from the patent "Stereoscopic optical system and image
pickup apparatus having the same". It has 11 elements with spherical surfaces only. The focal length
is 2.97 mm at f/2.91, with a half field of 90.05 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 16 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 90.05 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.885 | 1.9 | 2.001 / 29.1 | element 1 |
| 2 | 11.891 | 11.21 | air |  |
| 3 | -97.37 | 1.05 | 1.90043 / 37.4 | element 2 |
| 4 | 16.258 | 15 | air |  |
| 5 | -22.903 | 0.85 | 1.8515 / 40.8 | element 3 |
| 6 | 24.855 | 1.5 | air |  |
| 7 | 47.604 | 3.57 | 1.76182 / 26.5 | element 4 |
| 8 | -17.939 | 13.34 | air |  |
| 9 | infinity | 11.37 | 2.00069 / 25.5 |  |
| 10 | infinity | 1.58 | air |  |
| 11 | 70.039 | 1 | 1.7725 / 49.6 | element 5 |
| 12 | 12.185 | 4.46 | 1.51823 / 58.9 | element 6 |
| 13 | -13.095 | 3.05 | air |  |
| 14 | -11.269 | 1 | 1.90043 / 37.4 | element 7 |
| 15 | -13.285 | 2 | air |  |
| 16 | infinity | 2.15 | air | stop |
| 17 | infinity | 11.37 | 2.00069 / 25.5 |  |
| 18 | infinity | 2.69 | air |  |
| 19 | 25.771 | 3.25 | 1.51633 / 64.1 | element 8 |
| 20 | 108.049 | 3.48 | air |  |
| 21 | 12.93 | 2.74 | 1.51742 / 52.4 | element 9 |
| 22 | -37.831 | 0.66 | air |  |
| 23 | 48.898 | 0.75 | 2.001 / 29.1 | element 10 |
| 24 | 7.227 | 4.57 | 1.48749 / 70.2 | element 11 |
| 25 | -27.691 | 13.5 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.97 | mm | 0.0119 | printed | lens table of Example 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 13.5 | mm | 0.054 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
