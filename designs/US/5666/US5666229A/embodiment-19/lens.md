# Zoom lens, 10 elements, 38.796 to 110.533 mm, f/3.9 to 8.2

- lens: US5666229A/embodiment-19
- source: US5666229A
- example: Embodiment 19, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 38.796 to 110.533
- f_number: 3.9 to 8.2
- half_field_deg: 29.6 to 10.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length optical system". It has 10
elements with spherical surfaces only. The focal length is 38.796 to 110.533 mm at f/3.9 to 8.2,
with a half field of 29.6 to 10.8 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d6 | d8 | d12 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 38.7958 | 3.9 | 29.6 | 2.6847 | 5.9634 | 1.2558 | 14.0707 | 9.505905 |
| 2 | 110.5332 | 8.2 | 10.8 | 15.2484 | 1.507 | 5.7123 | 1.5071 | 52.52893 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.8434 | 3.893 | 1.5186 / 69.98 | element 1 |
| 2 | -39.8476 | 1.507 | 1.86074 / 23.01 | element 2 |
| 3 | -67.6229 | d3 | air |  |
| 4 | -21.7663 | 1.256 | 1.79668 / 45.37 | element 3 |
| 5 | 31.6545 | 2.763 | 1.86074 / 23.01 | element 4 |
| 6 | -203.4848 | d6 | air |  |
| 7 | -84.5769 | 1.758 | 1.58913 / 61.09 | element 5 |
| 8 | -26.0816 | d8 | air |  |
| 9 | infinity | 1.884 | air | stop |
| 10 | 34.9165 | 3.265 | 1.5186 / 69.98 | element 6 |
| 11 | -12.1485 | 1.507 | 1.80518 / 25.35 | element 7 |
| 12 | -20.8015 | d12 | air |  |
| 13 | -79.6581 | 2.888 | 1.80518 / 25.35 | element 8 |
| 14 | -24.1267 | 0.628 | air |  |
| 15 | -65.6891 | 1.381 | 1.84042 / 43.35 | element 9 |
| 16 | 653.3201 | 4.772 | air |  |
| 17 | -14.8026 | 1.507 | 1.77279 / 49.45 | element 10 |
| 18 | -567.1514 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.7958 | mm | 0.155 | printed | lens table of Embodiment 19 in text.md |
| f_2 | focal length | position 2 | 110.5332 | mm | 0.442 | printed | lens table of Embodiment 19 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.5049 | mm | 0.038 | printed | lens table of Embodiment 19 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 52.5253 | mm | 0.21 | printed | lens table of Embodiment 19 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
