# Zoom lens for a compact camera, 10 elements, 38.7878 to 110.515 mm, f/4.3 to 8.2

- lens: US5666229A/embodiment-15
- source: US5666229A
- example: Embodiment 15, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 38.7878 to 110.515
- f_number: 4.3 to 8.2
- half_field_deg: 29.4 to 10.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon for a compact 35 mm camera with five moving groups of positive, negative,
positive, positive and negative power. 10 elements, all surfaces spherical.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d7 | d9 | d13 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 38.7878 | 4.3 | 29.4 | 2.0721 | 4.6465 | 2.2605 | 15.3209 | 9.8656 |
| 2 | 110.5149 | 8.2 | 10.7 | 16.1372 | 1.507 | 5.4 | 1.2558 | 50.5415 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.9937 | 1.507 | 1.80518 / 25.35 | element 1 |
| 2 | 19.792 | 0.628 | air |  |
| 3 | 19.4934 | 4.144 | 1.51680 / 64.10 | element 2 |
| 4 | -172.1624 | d4 | air |  |
| 5 | -19.5053 | 1.256 | 1.79668 / 45.37 | element 3 |
| 6 | 17.5758 | 1.758 | 1.86074 / 23.01 | element 4 |
| 7 | 114.1474 | d7 | air |  |
| 8 | -105.8093 | 1.884 | 1.51860 / 69.98 | element 5 |
| 9 | -19.5673 | d9 | air |  |
| 10 | infinity | 1.884 | air | stop |
| 11 | 35.8829 | 3.014 | 1.58913 / 61.09 | element 6 |
| 12 | -12.3374 | 1.256 | 1.80518 / 25.35 | element 7 |
| 13 | -24.2023 | d13 | air |  |
| 14 | -94.6287 | 2.888 | 1.80518 / 25.35 | element 8 |
| 15 | -24.2511 | 0.628 | air |  |
| 16 | -64.1029 | 1.381 | 1.84042 / 43.35 | element 9 |
| 17 | 668.0727 | 4.395 | air |  |
| 18 | -15.3384 | 1.507 | 1.77279 / 49.45 | element 10 |
| 19 | -561.08 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.7878 | mm | 0.1552 | printed | Table 15 in text.md |
| f_2 | focal length | position 2 | 110.5149 | mm | 0.4421 | printed | Table 15 in text.md |
| bf_1 | back focal distance | position 1 | 9.8656 | mm | 0.05 | printed | Table 15 in text.md |
| bf_2 | back focal distance | position 2 | 50.5415 | mm | 0.126 | printed | Table 15 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 172.1624 for the radius of surface 4 and 3.642 for the thickness of element 1.
  They are -172.1624 and 1.507: The patent prints values of its conditions, and from them follow the
  focal lengths of the lens groups. The first group must have 62.26 mm, as printed it would have
  91.86 mm. With both corrections all printed focal lengths and image distances follow to four
  digits. 3.642 is the first thickness of example 13, 1.507 that of the similar examples 3 and 4.
- The table was read by an AI from the text of the patent and traced before it was taken.
