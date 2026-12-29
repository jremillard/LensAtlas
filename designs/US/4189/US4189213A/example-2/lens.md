# Zoom lens, 14 elements, 50 to 297.264 mm, f/4.5

- lens: US4189213A/example-2
- source: US4189213A
- example: Example 2, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 50 to 297.264
- f_number: 4.5
- half_field_deg: 24.3 to 4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nippon Kogaku K.K. from the patent "Zoom lens system". It has 14 elements with
spherical surfaces only. The focal length is 50 to 297.264 mm at f/4.5, with a half field of 24.3 to
4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: behind surface 15, at the distance s15 in the table, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d15 | s15 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 50 | 4.5 | 24.3 | 1.107 | 104.031 | 4.459 | 2.459 | 39.46482 |
| 2 | 122.505 | 4.5 | not given | 41.977 | 48.89 | 18.729 | 16.729 | 39.466369 |
| 3 | 297.264 | 4.5 | 4 | 67.286 | 2.247 | 40.063 | 38.063 | 39.464495 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 308.3 | 2 | 1.7495 / 35 | element 1 |
| 2 | 111 | 12 | 1.50032 / 81.9 | element 2 |
| 3 | -388.141 | 0.2 | air |  |
| 4 | 106.7 | 8 | 1.52 / 70.1 | element 3 |
| 5 | 2072.54 | d5 | air |  |
| 6 | 2900 | 2 | 1.713 / 53.9 | element 4 |
| 7 | 46.959 | 9.2 | air |  |
| 8 | -65.2 | 2 | 1.62041 / 60.3 | element 5 |
| 9 | 39.92 | 7.1 | 1.68893 / 31.1 | element 6 |
| 10 | -511.393 | d10 | air |  |
| 11 | 415.9 | 5.1 | 1.52 / 70.1 | element 7 |
| 12 | -83.802 | 0.2 | air |  |
| 13 | 68.5 | 10.2 | 1.52 / 70.1 | element 8 |
| 14 | -48.65 | 2 | 1.80518 / 25.5 | element 9 |
| 15 | -97.436 | d15 | air |  |
| 16 | -132 | 2 | 1.6935 / 53.6 | element 10 |
| 17 | 84.224 | 1.542 | air |  |
| 18 | 35.2 | 5.5 | 1.53256 / 46 | element 11 |
| 19 | 401.093 | 1 | air |  |
| 20 | 941.6 | 2 | 1.74443 / 49.4 | element 12 |
| 21 | 135.5 | 57.5 | air |  |
| 22 | -21.47 | 2.5 | 1.76684 / 46.6 | element 13 |
| 23 | -35.094 | 0.2 | air |  |
| 24 | 70 | 5.5 | 1.51783 / 61.1 | element 14 |
| 25 | -137.617 | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 50 | mm | 0.5 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.466 | mm | 0.158 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 122.505 | mm | 0.49 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 39.466 | mm | 0.158 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 297.264 | mm | 1.19 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 39.466 | mm | 0.158 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints 4.459, 16.729 and 38.063 for the space after surface 15. The first is the whole
  space, the other two are only the part up to the diaphragm, 2.0 less: only so are the printed
  focal lengths and back focus right.
