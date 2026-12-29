# Zoom lens, 11 elements, 39 to 153.976 mm, f/4.52 to 10.91

- lens: US5630181A/embodiment-5
- source: US5630181A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 153.976
- f_number: 4.52 to 10.91
- half_field_deg: 28.99 to 7.79
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length optical system". It has 11
elements with spherical surfaces only. The focal length is 39 to 153.976 mm at f/4.52 to 10.91, with
a half field of 28.99 to 7.79 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 | d15 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 38.9997 | 4.52 | 28.99 | 2.1456 | 4.811 | 2.7619 | 16.6231 | 7.949347 |
| 2 | 75.7269 | 7.07 | 15.41 | 12.6276 | 3.0745 | 4.4984 | 9.0536 | 27.42146 |
| 3 | 153.976 | 10.91 | 7.79 | 24.8463 | 1.8932 | 5.6796 | 2.0194 | 60.98515 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.4858 | 4.291 | 1.48749 / 70.45 | element 1 |
| 2 | -43.9036 | 1.388 | 1.84666 / 23.83 | element 2 |
| 3 | -73.8093 | d3 | air |  |
| 4 | -30.1948 | 1.01 | 1.835 / 42.97 | element 3 |
| 5 | 21.5336 | 1.01 | air |  |
| 6 | 19.0199 | 2.903 | 1.7552 / 27.53 | element 4 |
| 7 | -35.1365 | 0.631 | air |  |
| 8 | -20.7615 | 1.01 | 1.835 / 43.97 | element 5 |
| 9 | -296.1808 | d9 | air |  |
| 10 | 1262.136 | 2.019 | 1.48749 / 70.45 | element 6 |
| 11 | -19.6222 | d11 | air |  |
| 12 | infinity | 2.272 | air | stop |
| 13 | 24.9633 | 4.418 | 1.48749 / 70.45 | element 7 |
| 14 | -12.6995 | 1.262 | 1.84666 / 23.83 | element 8 |
| 15 | -23.8723 | d15 | air |  |
| 16 | -67.4387 | 3.408 | 1.84666 / 23.83 | element 9 |
| 17 | -21.6935 | 1.262 | air |  |
| 18 | -27.3777 | 1.262 | 1.8155 / 44.54 | element 10 |
| 19 | -156.2222 | 4.488 | air |  |
| 20 | -14.2729 | 1.515 | 1.7725 / 49.61 | element 11 |
| 21 | -91.7073 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.9997 | mm | 0.156 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 75.7269 | mm | 0.303 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 153.976 | mm | 0.616 | printed | lens table of Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.9513 | mm | 0.0318 | printed | lens table of Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 27.4254 | mm | 0.11 | printed | lens table of Embodiment 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 60.9925 | mm | 0.244 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
