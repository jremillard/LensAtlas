# Zoom lens, 11 elements, 39 to 153.985 mm, f/4.48 to 10.97

- lens: US5630181A/embodiment-2
- source: US5630181A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 153.985
- f_number: 4.48 to 10.97
- half_field_deg: 29.33 to 7.81
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length optical system". It has 11
elements with spherical surfaces only. The focal length is 39 to 153.985 mm at f/4.48 to 10.97, with
a half field of 29.33 to 7.81 degrees. The table gives 3 positions.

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
| 1 | 39.0002 | 4.48 | 29.33 | 2.1456 | 4.2722 | 2.6695 | 17.7728 | 7.949948 |
| 2 | 75.73 | 6.93 | 15.41 | 12.6466 | 2.1564 | 4.7854 | 10.0913 | 27.53552 |
| 3 | 153.9854 | 10.97 | 7.81 | 24.0598 | 1.8932 | 5.0486 | 2.0194 | 65.87712 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.5516 | 4.291 | 1.48749 / 70.45 | element 1 |
| 2 | -40.7258 | 1.388 | 1.84666 / 23.83 | element 2 |
| 3 | -67.5518 | d3 | air |  |
| 4 | -29.3661 | 1.01 | 1.835 / 42.97 | element 3 |
| 5 | 19.6427 | 0.884 | air |  |
| 6 | 18.7262 | 2.651 | 1.80518 / 25.46 | element 4 |
| 7 | -57.9712 | 0.631 | air |  |
| 8 | -22.9752 | 1.01 | 1.835 / 43.97 | element 5 |
| 9 | -125.0045 | d9 | air |  |
| 10 | 1262.136 | 2.019 | 1.48749 / 70.45 | element 6 |
| 11 | -20.5115 | d11 | air |  |
| 12 | infinity | 2.272 | air | stop |
| 13 | 28.1872 | 4.418 | 1.48749 / 70.45 | element 7 |
| 14 | -11.4974 | 1.262 | 1.84666 / 23.83 | element 8 |
| 15 | -20.1493 | d15 | air |  |
| 16 | -55.7597 | 3.408 | 1.84666 / 23.83 | element 9 |
| 17 | -20.0522 | 1.557 | air |  |
| 18 | -22.0708 | 1.262 | 1.835 / 43.97 | element 10 |
| 19 | -80.7679 | 4.049 | air |  |
| 20 | -15.2249 | 1.515 | 1.7725 / 49.61 | element 11 |
| 21 | -80.3585 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.0002 | mm | 0.156 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 75.73 | mm | 0.303 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 153.9854 | mm | 0.616 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.9519 | mm | 0.0318 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 27.5392 | mm | 0.11 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 65.8801 | mm | 0.264 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
