# Zoom lens, 10 elements, 77.89 to 193.59 mm, f/4.5

- lens: US4650291A/example-1
- source: US4650291A
- example: Example 1, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 77.89 to 193.59
- f_number: 4.5
- half_field_deg: 15.5 to 6.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 10 elements with spherical
surfaces only. The focal length is 77.89 to 193.59 mm at f/4.5, with a half field of 15.5 to 6.4
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d8 | d18 |
|---|---|---|---|---|---|---|
| 1 | 77.89 | 4.5 | 15.5 | 1.57 | 14.8 | 50.070792 |
| 2 | 139.51 | 4.5 | not given | 44.63 | 7.74 | 50.070738 |
| 3 | 193.59 | 4.5 | 6.4 | 59.83 | 1.55 | 50.054294 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 88.52 | 2.6 | 1.80518 / 25.4 | element 1 |
| 2 | 44.81 | 9.3 | 1.6393 / 44.9 | element 2 |
| 3 | -326.99 | d3 | air |  |
| 4 | -194.94 | 1.45 | 1.7725 / 49.6 | element 3 |
| 5 | 60.82 | 2.35 | air |  |
| 6 | -53.91 | 2.5 | 1.7725 / 49.6 | element 4 |
| 7 | 27.4 | 4.1 | 1.84666 / 23.9 | element 5 |
| 8 | 187.07 | d8 | air |  |
| 9 | 209.26 | 2.6 | 1.6935 / 53.2 | element 6 |
| 10 | -65.14 | 0.15 | air |  |
| 11 | 46.86 | 4.8 | 1.67003 / 47.3 | element 7 |
| 12 | -37.24 | 1.5 | 1.84666 / 23.9 | element 8 |
| 13 | 1223.59 | 2.5 | air |  |
| 14 | infinity | 35.2 | air | stop |
| 15 | 127.06 | 3.5 | 1.58913 / 61 | element 9 |
| 16 | -82.62 | 17.5 | air |  |
| 17 | -29.18 | 4.3 | 1.6228 / 57 | element 10 |
| 18 | -63.65 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 77.89 | mm | 0.312 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 139.51 | mm | 0.558 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 193.59 | mm | 0.774 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the patent prints the range of 2ω in the wrong order, the small angle first.
