# Zoom lens, 11 elements, 39.2 to 111.3 mm, f/4 to 8.2

- lens: US5499141A/example-3
- source: US5499141A
- example: Example 3, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.2 to 111.3
- f_number: 4 to 8.2
- half_field_deg: 29.6 to 10.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 11 elements with spherical
surfaces only. The focal length is 39.2 to 111.3 mm at f/4 to 8.2, with a half field of 29.6 to 10.8
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d7 | d9 | d15 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 39.2 | 4 | 29.6 | 2.0231 | 1.7729 | 6.8043 | 14.6915 | 9.530542 |
| 2 | 62.6 | 5.5 | 18.6 | 8.9913 | 3.6733 | 4.9039 | 7.7233 | 24.717905 |
| 3 | 111.3 | 8.2 | 10.8 | 15.4527 | 6.2072 | 2.37 | 1.2619 | 53.493078 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.3709 | 1.647 | 1.80518 / 25.35 | element 1 |
| 2 | 22.8367 | 0.634 | air |  |
| 3 | 22.7973 | 3.928 | 1.6228 / 57.03 | element 2 |
| 4 | -238.8026 | d4 | air |  |
| 5 | -37.2609 | 1.267 | 1.77279 / 49.45 | element 3 |
| 6 | 18.5908 | 2.914 | 1.7552 / 27.61 | element 4 |
| 7 | -148.0219 | d7 | air |  |
| 8 | -25.574 | 1.267 | 1.77279 / 49.45 | element 5 |
| 9 | -51.6916 | d9 | air |  |
| 10 | infinity | 1.9 | air | stop |
| 11 | 81.5528 | 2.027 | 1.62041 / 60.14 | element 6 |
| 12 | -44.9562 | 0.127 | air |  |
| 13 | 48.7867 | 3.421 | 1.5186 / 69.98 | element 7 |
| 14 | -12.7597 | 1.52 | 1.80518 / 25.35 | element 8 |
| 15 | -22.6826 | d15 | air |  |
| 16 | -60.8357 | 2.787 | 1.7552 / 27.61 | element 9 |
| 17 | -22.3536 | 1.394 | air |  |
| 18 | -35.5209 | 1.52 | 1.7481 / 52.3 | element 10 |
| 19 | -188.9484 | 4.688 | air |  |
| 20 | -14.9094 | 1.52 | 1.713 / 53.93 | element 11 |
| 21 | -136.7193 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.2 | mm | 0.157 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.5317 | mm | 0.0381 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 62.6 | mm | 0.25 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 24.7211 | mm | 0.0989 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 111.3 | mm | 0.445 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 53.5031 | mm | 0.214 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
