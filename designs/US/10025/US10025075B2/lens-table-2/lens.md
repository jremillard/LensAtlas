# Zoom lens, 15 elements, 58.01 to 238 mm, f/4.16 to 5.88

- lens: US10025075B2/lens-table-2
- source: US10025075B2
- example: Lens table 2, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 58.01 to 238
- f_number: 4.16 to 5.88
- half_field_deg: 13.25 to 3.28
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 15 elements with spherical surfaces only. The focal length is 58.01 to
238 mm at f/4.16 to 5.88, with a half field of 13.25 to 3.28 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 16 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d16 | d21 | d25 | d27 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 58.01 | 4.16 | 13.25 | 5.87 | 24.92 | 19.96 | 4.1 | 11.86 | 40.032533 |
| 2 | 133.7 | 5.09 | 5.83 | 43.27 | 11.49 | 21.96 | 8.13 | 7.83 | 51.446231 |
| 3 | 238 | 5.88 | 3.28 | 60.87 | 1.49 | 26.58 | 8.16 | 7.8 | 56.83087 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.574 | 4.71 | 1.48749 / 70.2 | element 1 |
| 2 | -553.304 | 0.15 | air |  |
| 3 | 93.333 | 1.7 | 1.65412 / 39.7 | element 2 |
| 4 | 36.686 | 6.86 | 1.48749 / 70.2 | element 3 |
| 5 | 209.042 | d5 | air |  |
| 6 | -304.867 | 0.8 | 1.713 / 53.9 | element 4 |
| 7 | 18.724 | 2.72 | 1.80809 / 22.8 | element 5 |
| 8 | 45.113 | 2.1 | air |  |
| 9 | -35.845 | 0.8 | 1.77077 / 49.9 | element 6 |
| 10 | 410.714 | d10 | air |  |
| 11 | 59.413 | 3.45 | 1.76385 / 48.5 | element 7 |
| 12 | -61.689 | 0.3 | air |  |
| 13 | 35.134 | 4.12 | 1.497 / 81.5 | element 8 |
| 14 | -51.421 | 1.12 | 1.90366 / 31.3 | element 9 |
| 15 | 213.538 | 4.48 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | -131.955 | 1 | 1.8 / 29.8 | element 10 |
| 18 | 18.294 | 4 | 1.51742 / 52.4 | element 11 |
| 19 | -69.004 | 1 | air |  |
| 20 | 28.751 | 2.86 | 1.834 / 37.2 | element 12 |
| 21 | 107.786 | d21 | air |  |
| 22 | -31.013 | 2.18 | 1.90366 / 31.3 | element 13 |
| 23 | -23.84 | 1.7 | air |  |
| 24 | -25.459 | 0.7 | 1.48749 / 70.2 | element 14 |
| 25 | 35.53 | d25 | air |  |
| 26 | 66.834 | 2.38 | 1.83602 / 39.7 | element 15 |
| 27 | -288.201 | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 58.01 | mm | 0.232 | printed | lens table of Lens table 2 in text.md |
| f_2 | focal length | position 2 | 133.7 | mm | 0.535 | printed | lens table of Lens table 2 in text.md |
| f_3 | focal length | position 3 | 238 | mm | 0.952 | printed | lens table of Lens table 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 40.04 | mm | 0.16 | printed | lens table of Lens table 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 51.47 | mm | 0.206 | printed | lens table of Lens table 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 56.85 | mm | 0.227 | printed | lens table of Lens table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
