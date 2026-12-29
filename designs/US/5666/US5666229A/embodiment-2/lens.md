# Zoom lens, 10 elements, 38.588 to 110.034 mm, f/4.2 to 8.2

- lens: US5666229A/embodiment-2
- source: US5666229A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.588 to 110.034
- f_number: 4.2 to 8.2
- half_field_deg: 29.6 to 10.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length optical system". It has 10
elements with spherical surfaces only. The focal length is 38.588 to 110.034 mm at f/4.2 to 8.2,
with a half field of 29.6 to 10.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d10 | d14 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 38.5878 | 4.2 | 29.6 | 2.1268 | 3.8183 | 2.4853 | 14.9351 | 9.965875 |
| 2 | 62.5538 | 5.6 | 18.6 | 9.2518 | 3.0683 | 3.2353 | 7.8101 | 25.257 |
| 3 | 110.0344 | 8.2 | 10.9 | 15.2518 | 1.3183 | 4.9853 | 1.8101 | 51.92677 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.4519 | 1.5 | 1.80518 / 25.35 | element 1 |
| 2 | 18.3645 | 0.625 | air |  |
| 3 | 17.8638 | 4.125 | 1.5168 / 64.1 | element 2 |
| 4 | -353.3817 | d4 | air |  |
| 5 | -24.7098 | 1.25 | 1.79668 / 45.37 | element 3 |
| 6 | 12.8098 | 0.625 | air |  |
| 7 | 13.8214 | 2.375 | 1.80518 / 25.35 | element 4 |
| 8 | 80.4735 | d8 | air |  |
| 9 | -156.8709 | 1.875 | 1.72 / 50.19 | element 5 |
| 10 | -29.8857 | d10 | air |  |
| 11 | infinity | 1.875 | air | stop |
| 12 | 40.3162 | 3.875 | 1.5186 / 69.98 | element 6 |
| 13 | -9.4139 | 1.5 | 1.80518 / 25.35 | element 7 |
| 14 | -15.6702 | d14 | air |  |
| 15 | -185.0224 | 3.125 | 1.80518 / 25.35 | element 8 |
| 16 | -25.8914 | 0.625 | air |  |
| 17 | -41.5681 | 1.375 | 1.84042 / 43.35 | element 9 |
| 18 | 383.4941 | 4.375 | air |  |
| 19 | -15.7164 | 1.5 | 1.77279 / 49.45 | element 10 |
| 20 | -154.3462 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.5878 | mm | 0.154 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 62.5538 | mm | 0.25 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 110.0344 | mm | 0.44 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.9656 | mm | 0.0399 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 25.2565 | mm | 0.101 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 51.9257 | mm | 0.208 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
