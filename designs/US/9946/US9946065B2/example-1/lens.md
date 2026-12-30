# Zoom lens, 15 elements, 392.65 mm, f/2.9

- lens: US9946065B2/example-1
- source: US9946065B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 392.65
- f_number: 2.9
- half_field_deg: 3.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 15 elements with spherical surfaces only. The focal length is 392.65 mm
at f/2.9, with a half field of 3.15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 14 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 3.15 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 213.406 | 17.49 | 1.5927 / 35.3 | element 1 |
| 2 | -744.182 | 32.02 | air |  |
| 3 | 115.001 | 23 | 1.43387 / 95.1 | element 2 |
| 4 | -356.27 | 0.31 | air |  |
| 5 | -347.207 | 3.8 | 1.7876 / 23.4 | element 3 |
| 6 | 211.329 | 10 | air |  |
| 7 | 91.746 | 13.57 | 1.43387 / 95.1 | element 4 |
| 8 | 899.717 | 1 | air |  |
| 9 | 69.524 | 6 | 1.48749 / 70.2 | element 5 |
| 10 | 50.681 | 25.39 | air |  |
| 11 | -617.793 | 6.74 | 1.92286 / 20.9 | element 6 |
| 12 | -110.542 | 2.6 | 1.8217 / 35.9 | element 7 |
| 13 | 111.977 | 67.17 | air |  |
| 14 | infinity | 10 | air | stop |
| 15 | 85.641 | 5.67 | 1.7443 / 30.2 | element 8 |
| 16 | 1871.71 | 2.05 | 1.82693 / 28.7 | element 9 |
| 17 | -2324.897 | 10.16 | air |  |
| 18 | 87.907 | 2.92 | 1.90335 / 32.9 | element 10 |
| 19 | 1264.786 | 1.71 | 1.66155 / 56.7 | element 11 |
| 20 | 44.216 | 3.73 | air |  |
| 21 | -195.875 | 1.63 | 1.90207 / 36.3 | element 12 |
| 22 | 73.612 | 10.63 | air |  |
| 23 | 100.684 | 5.04 | 1.56472 / 44.2 | element 13 |
| 24 | 11254.788 | 19.98 | air |  |
| 25 | 114.866 | 9.34 | 1.735 / 43.3 | element 14 |
| 26 | -71.428 | 1.91 | 1.87317 / 21.8 | element 15 |
| 27 | -251.303 | 8.98 | air |  |
| 28 | infinity | 2.2 | 1.51633 / 64.1 |  |
| 29 | infinity | 63.03 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 392.65 | mm | 1.57 | printed | lens table of Example 1 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 73.46 | mm | 0.294 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
