# Zoom lens, 10 elements, 41 to 78 mm, f/3.5 to 5.55

- lens: US5715097A/embodiment-7
- source: US5715097A
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 41 to 78
- f_number: 3.5 to 5.55
- half_field_deg: 32.52 to 17.64
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 10 elements with spherical
surfaces only. The focal length is 41 to 78 mm at f/3.5 to 5.55, with a half field of 32.52 to 17.64
degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d18 | d20 |
|---|---|---|---|---|---|---|
| 1 | 41 | 3.5 | 32.515 | 25.33128 | 4.99987 | 44.414882 |
| 2 | 56 | 4.37 | 23.705 | 12.15658 | 15.99237 | 44.415778 |
| 3 | 78 | 5.55 | 17.64 | 1.99968 | 32.11467 | 44.417439 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 68.8469 | 1.6 | 1.65844 / 50.8 | element 1 |
| 2 | 18.6778 | 8.3 | air |  |
| 3 | -68.8979 | 1.1 | 1.6968 / 55.6 | element 2 |
| 4 | 129.2316 | 0.5 | air |  |
| 5 | 35.5473 | 3.3 | 1.69895 / 30 | element 3 |
| 6 | 417.8897 | d6 | air |  |
| 7 | 24.5488 | 3.8 | 1.6228 / 57 | element 4 |
| 8 | -39 | 1 | 1.72342 / 37.9 | element 5 |
| 9 | -298.9188 | 1 | air |  |
| 10 | 19.9715 | 1 | 1.7552 / 27.6 | element 6 |
| 11 | 14.7779 | 8.69867 | air |  |
| 12 | infinity | 0.5 | air | stop |
| 13 | 15.6193 | 4 | 1.54813 / 45.9 | element 7 |
| 14 | 117.4072 | 1 | air |  |
| 15 | -127.1742 | 6 | 1.7495 / 35.2 | element 8 |
| 16 | 16.0323 | 1.5 | air |  |
| 17 | 30.3911 | 4.5 | 1.67003 / 47.1 | element 9 |
| 18 | -68.1296 | d18 | air |  |
| 19 | 76.4014 | 1.5 | 1.64 / 60 | element 10 |
| 20 | 54.2347 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 41 | mm | 0.164 | printed | lens table of Embodiment 7 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 44.41298 | mm | 0.178 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 56 | mm | 0.224 | printed | lens table of Embodiment 7 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 44.41298 | mm | 0.178 | printed | lens table of Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 78 | mm | 0.312 | printed | lens table of Embodiment 7 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 44.41298 | mm | 0.178 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
