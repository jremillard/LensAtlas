# Zoom lens, 15 elements, 82.1 to 198.34 mm, f/4.5

- lens: US4650291A/example-5
- source: US4650291A
- example: Example 5, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 82.1 to 198.34
- f_number: 4.5
- half_field_deg: 14.75 to 6.25
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 15 elements with spherical
surfaces only. The focal length is 82.1 to 198.34 mm at f/4.5, with a half field of 14.75 to 6.25
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d8 | d25 |
|---|---|---|---|---|---|---|
| 1 | 82.1 | 4.5 | 14.75 | 1.09 | 14.28 | 39.671147 |
| 2 | 139.92 | 4.5 | not given | 41.37 | 7.99 | 39.708123 |
| 3 | 198.34 | 4.5 | 6.25 | 58.22 | 1.64 | 39.721329 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 86.87 | 2.6 | 1.80518 / 25.4 | element 1 |
| 2 | 45.18 | 9.3 | 1.6393 / 44.9 | element 2 |
| 3 | -366.55 | d3 | air |  |
| 4 | -259.07 | 1.45 | 1.7725 / 49.6 | element 3 |
| 5 | 68.23 | 2.35 | air |  |
| 6 | -49.04 | 2.5 | 1.7725 / 49.6 | element 4 |
| 7 | 26.78 | 4.1 | 1.84666 / 23.9 | element 5 |
| 8 | 154.59 | d8 | air |  |
| 9 | 765.88 | 1.7 | 1.64769 / 33.8 | element 6 |
| 10 | 33.84 | 6.2 | 1.58913 / 61 | element 7 |
| 11 | -50.25 | 1.5 | air |  |
| 12 | infinity | 1.83 | air | stop |
| 13 | 46 | 6 | 1.51633 / 64.1 | element 8 |
| 14 | -53.01 | 1 | 1.72047 / 34.7 | element 9 |
| 15 | -630.24 | 0.15 | air |  |
| 16 | 41.11 | 3.8 | 1.51633 / 64.1 | element 10 |
| 17 | 279.98 | 10.87 | air |  |
| 18 | 19.88 | 2 | 1.68893 / 31.1 | element 11 |
| 19 | 16.78 | 22.62 | air |  |
| 20 | 129.31 | 1.8 | 1.84666 / 23.9 | element 12 |
| 21 | -410.45 | 1.8 | 1.7725 / 49.6 | element 13 |
| 22 | 37.9 | 23.36 | air |  |
| 23 | 45.78 | 4.3 | 1.618 / 63.4 | element 14 |
| 24 | 747.87 | 1.1 | 1.7552 / 27.5 | element 15 |
| 25 | 152.87 | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 82.1 | mm | 0.328 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 139.92 | mm | 0.56 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 198.34 | mm | 0.793 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the patent prints the range of 2ω in the wrong order, the small angle first.
