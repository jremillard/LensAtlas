# Zoom lens, 12 elements, 38.8 to 121.818 mm, f/4.2 to 9.1

- lens: US5666229A/embodiment-22
- source: US5666229A
- example: Embodiment 22, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.8 to 121.818
- f_number: 4.2 to 9.1
- half_field_deg: 29.6 to 9.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length optical system". It has 12
elements with spherical surfaces only. The focal length is 38.8 to 121.818 mm at f/4.2 to 9.1, with
a half field of 29.6 to 9.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d13 | d17 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 38.8004 | 4.2 | 29.6 | 2.1349 | 3.5163 | 4.0186 | 14.2797 | 9.471214 |
| 2 | 75.5681 | 6.4 | 15.7 | 12.3788 | 2.1298 | 5.4051 | 6.1305 | 31.17084 |
| 3 | 121.8183 | 9.1 | 9.9 | 17.2777 | 1.0047 | 6.5302 | 1.8837 | 56.43229 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -100.5729 | 1.5 | 1.80384 / 33.89 | element 1 |
| 2 | 42.6868 | 3.51 | 1.56384 / 60.69 | element 2 |
| 3 | -71.3582 | 0.13 | air |  |
| 4 | 39.2139 | 3.01 | 1.6228 / 57.03 | element 3 |
| 5 | -183.95 | d5 | air |  |
| 6 | -31.2574 | 1.26 | 1.80411 / 46.54 | element 4 |
| 7 | 26.1122 | 1 | air |  |
| 8 | 18.5106 | 2.76 | 1.78472 / 25.8 | element 5 |
| 9 | -85.1359 | 1 | air |  |
| 10 | -21.4109 | 1.26 | 1.76684 / 46.8 | element 6 |
| 11 | 301.5949 | d11 | air |  |
| 12 | -2139.4562 | 1.88 | 1.5186 / 69.98 | element 7 |
| 13 | -17.717 | d13 | air |  |
| 14 | 23.2348 | 3.27 | 1.53996 / 59.6 | element 8 |
| 15 | -12.1777 | 1.26 | 1.80518 / 25.35 | element 9 |
| 16 | -32.5065 | 0.63 | air |  |
| 17 | infinity | d17 | air | stop |
| 18 | -64.1787 | 2.89 | 1.80518 / 25.35 | element 10 |
| 19 | -18.9047 | 0.68 | air |  |
| 20 | -25.1436 | 1.26 | 1.84042 / 45.35 | element 11 |
| 21 | -120.8813 | 4.1 | air |  |
| 22 | -12.9063 | 1.51 | 1.77279 / 49.45 | element 12 |
| 23 | -53.5807 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.8004 | mm | 0.155 | printed | lens table of Embodiment 22 in text.md |
| f_2 | focal length | position 2 | 75.5681 | mm | 0.302 | printed | lens table of Embodiment 22 in text.md |
| f_3 | focal length | position 3 | 121.8183 | mm | 0.487 | printed | lens table of Embodiment 22 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.4962 | mm | 0.038 | printed | lens table of Embodiment 22 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 31.2449 | mm | 0.125 | printed | lens table of Embodiment 22 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 56.5986 | mm | 0.226 | printed | lens table of Embodiment 22 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
