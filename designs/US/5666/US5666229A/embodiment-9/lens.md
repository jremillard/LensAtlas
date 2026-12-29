# Zoom lens, 9 elements, 38.567 to 109.982 mm, f/4.3 to 8.2

- lens: US5666229A/embodiment-9
- source: US5666229A
- example: Embodiment 9, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 38.567 to 109.982
- f_number: 4.3 to 8.2
- half_field_deg: 28.9 to 10.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length optical system". It has 9
elements with spherical surfaces only. The focal length is 38.567 to 109.982 mm at f/4.3 to 8.2,
with a half field of 28.9 to 10.7 degrees. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d7 | d9 | d13 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 38.5666 | 4.3 | 28.9 | 2.2306 | 3.963 | 2.8092 | 15.8838 | 9.76885 |
| 2 | 109.9816 | 8.2 | 10.7 | 16.3481 | 1.463 | 5.3092 | 1.7662 | 52.00269 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.6555 | 3.875 | 1.5186 / 69.98 | element 1 |
| 2 | -40.9499 | 1.5 | 1.86074 / 23.01 | element 2 |
| 3 | -69.3153 | d3 | air |  |
| 4 | -22.5724 | 1.25 | 1.79668 / 45.37 | element 3 |
| 5 | 16.25 | 0.875 | air |  |
| 6 | 16.8559 | 2.125 | 1.80518 / 25.35 | element 4 |
| 7 | 82.9412 | d7 | air |  |
| 8 | -699.6477 | 1.875 | 1.717 / 48.04 | element 5 |
| 9 | -29.9783 | d9 | air |  |
| 10 | infinity | 1.875 | air | stop |
| 11 | 42.3084 | 3.502 | 1.5168 / 64.1 | element 6 |
| 12 | -10.2134 | 1.5 | 1.80518 / 25.35 | element 7 |
| 13 | -17.5701 | d13 | air |  |
| 14 | -27.5027 | 2.875 | 1.86074 / 27.61 | element 8 |
| 15 | -21.0986 | 6.425 | air |  |
| 16 | -16.4134 | 1.5 | 1.77279 / 49.45 | element 9 |
| 17 | 683.1664 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.5666 | mm | 0.154 | printed | lens table of Embodiment 9 in text.md |
| f_2 | focal length | position 2 | 109.9816 | mm | 0.44 | printed | lens table of Embodiment 9 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.7695 | mm | 0.0391 | printed | lens table of Embodiment 9 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 52.0053 | mm | 0.208 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
