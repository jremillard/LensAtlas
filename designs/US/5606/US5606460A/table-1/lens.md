# Zoom lens, 10 elements, 38.8 to 98 mm, f/4.3 to 7.6

- lens: US5606460A/table-1
- source: US5606460A
- example: Table 1, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.8 to 98
- f_number: 4.3 to 7.6
- half_field_deg: 29.3 to 12.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 10 elements with spherical
surfaces only. The focal length is 38.8 to 98 mm at f/4.3 to 7.6, with a half field of 29.3 to 12.1
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d12 | d18 |
|---|---|---|---|---|---|---|
| 1 | 38.8 | 4.3 | 29.3 | 2.7697 | 16.3041 | 10.57927 |
| 2 | 62.8 | 5.7 | 18.4 | 11.4454 | 7.6284 | 27.983481 |
| 3 | 98 | 7.6 | 12.1 | 17.818 | 1.2559 | 51.640117 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.1644 | 3.516 | 1.5186 / 69.98 | element 1 |
| 2 | -47.843 | 1.381 | 1.86074 / 23.01 | element 2 |
| 3 | -84.1902 | d3 | air |  |
| 4 | -19.1336 | 1.256 | 1.7481 / 52.3 | element 3 |
| 5 | 16.6081 | 3.077 | 1.86074 / 23.01 | element 4 |
| 6 | 68.6075 | 1.884 | air |  |
| 7 | infinity | 1.884 | air | stop |
| 8 | 213.0947 | 2.763 | 1.5168 / 64.1 | element 5 |
| 9 | -8.8659 | 1.256 | 1.80518 / 25.35 | element 6 |
| 10 | -16.253 | 0.126 | air |  |
| 11 | 100.1872 | 1.884 | 1.62041 / 60.14 | element 7 |
| 12 | -23.1243 | d12 | air |  |
| 13 | -55.4179 | 2.888 | 1.80518 / 25.35 | element 8 |
| 14 | -23.1413 | 1.381 | air |  |
| 15 | -33.4423 | 1.381 | 1.84042 / 43.35 | element 9 |
| 16 | -77.4639 | 3.516 | air |  |
| 17 | -16.8638 | 1.507 | 1.77279 / 49.45 | element 10 |
| 18 | -188.6525 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.8 | mm | 0.155 | printed | lens table of Table 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 10.578 | mm | 0.0423 | printed | lens table of Table 1 in text.md |
| f_2 | focal length | position 2 | 62.8 | mm | 0.251 | printed | lens table of Table 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 27.9794 | mm | 0.112 | printed | lens table of Table 1 in text.md |
| f_3 | focal length | position 3 | 98 | mm | 0.392 | printed | lens table of Table 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 51.6296 | mm | 0.207 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
