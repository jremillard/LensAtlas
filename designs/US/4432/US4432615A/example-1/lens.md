# Zoom lens, 16 elements, 51.3 to 131.5 mm, f/3.5

- lens: US4432615A/example-1
- source: US4432615A
- example: Example 1, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 51.3 to 131.5
- f_number: 3.5
- half_field_deg: 22.9 to 9.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 16 elements with spherical
surfaces only. The focal length is 51.3 to 131.5 mm at f/3.5, with a half field of 22.9 to 9.3
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: behind surface 14, at the distance s14 in the table, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d14 | s14 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 51.3 | 3.5 | 22.9 | 2.1 | 28.026 | 9.5 | 8.4 | 36.89824 |
| 2 | 90 | 3.5 | not given | 23.195 | 5.672 | 10.76 | 9.66 | 36.896707 |
| 3 | 131.5 | 3.5 | 9.3 | 34.094 | 2.813 | 2.72 | 1.62 | 36.897158 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 105.47 | 2.65 | 1.80518 / 25.4 | element 1 |
| 2 | 50.9225 | 7.4 | 1.65844 / 50.9 | element 2 |
| 3 | 264.5 | 0.15 | air |  |
| 4 | 72.878 | 5 | 1.6968 / 55.5 | element 3 |
| 5 | 712.136 | d5 | air |  |
| 6 | -443.3 | 1.7 | 1.7725 / 49.6 | element 4 |
| 7 | 25.942 | 4.691 | air |  |
| 8 | -109.4 | 1.6 | 1.7725 / 49.6 | element 5 |
| 9 | 75.402 | 1.88 | air |  |
| 10 | 45.2119 | 3.6 | 1.80518 / 25.4 | element 6 |
| 11 | -891.83 | d11 | air |  |
| 12 | -70 | 1.3 | 1.60311 / 60.7 | element 7 |
| 13 | 146.56 | 2 | 1.60342 / 38 | element 8 |
| 14 | -315.75 | d14 | air |  |
| 15 | 68.936 | 3.9 | 1.6968 / 55.5 | element 9 |
| 16 | -92.5 | 0.15 | air |  |
| 17 | 58.2631 | 4.838 | 1.48749 / 70.1 | element 10 |
| 18 | -48.07 | 1.4 | 1.7495 / 35.3 | element 11 |
| 19 | 273.93 | 0.15 | air |  |
| 20 | 26.228 | 2 | 1.7552 / 27.5 | element 12 |
| 21 | 20.342 | 4.488 | 1.48749 / 70.1 | element 13 |
| 22 | 53.45 | 28.6 | air |  |
| 23 | 149.3 | 3.44 | 1.53358 / 51.6 | element 14 |
| 24 | -57.8764 | 3.62 | air |  |
| 25 | -20.4571 | 1.7 | 1.7725 / 49.6 | element 15 |
| 26 | -76.4693 | 0.15 | air |  |
| 27 | 67.108 | 3.15 | 1.54739 / 53.6 | element 16 |
| 28 | -417.243 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.3 | mm | 0.205 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 90 | mm | 0.36 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 131.5 | mm | 0.526 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is 1.1 mm in front of surface 15 with the object at infinity. The
  distances behind surface 14 are calculated from that.
