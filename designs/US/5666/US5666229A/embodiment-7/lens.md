# Zoom lens for a compact camera, 10 elements, 38.6251 to 110.001 mm, f/3.8 to 8.2

- lens: US5666229A/embodiment-7
- source: US5666229A
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 38.6251 to 110.001
- f_number: 3.8 to 8.2
- half_field_deg: 29.6 to 10.8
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
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d8 | d10 | d14 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 38.6251 | 3.8 | 29.6 | 2.125 | 3.875 | 2.5001 | 16.0323 | 9.7235 |
| 2 | 110.0014 | 8.2 | 10.8 | 16.6571 | 1.375 | 5.0001 | 1.5 | 51.2989 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.1906 | 1.5 | 1.80518 / 25.35 | element 1 |
| 2 | 19.8695 | 0.625 | air |  |
| 3 | 19.0287 | 4.125 | 1.51680 / 64.10 | element 2 |
| 4 | -469.2893 | d4 | air |  |
| 5 | -22.3572 | 1.25 | 1.79668 / 45.37 | element 3 |
| 6 | 16.25 | 0.875 | air |  |
| 7 | 17.1715 | 2.125 | 1.80518 / 25.35 | element 4 |
| 8 | 79.1521 | d8 | air |  |
| 9 | 162.6674 | 1.875 | 1.71700 / 48.04 | element 5 |
| 10 | -29.1933 | d10 | air |  |
| 11 | infinity | 1.875 | air | stop |
| 12 | 57.5046 | 4.83 | 1.51860 / 69.98 | element 6 |
| 13 | -10.284 | 1.5 | 1.80518 / 25.41 | element 7 |
| 14 | -17.893 | d14 | air |  |
| 15 | -142.9014 | 3.125 | 1.80518 / 25.35 | element 8 |
| 16 | -26.3479 | 0.125 | air |  |
| 17 | -45.0584 | 1.375 | 1.84042 / 43.35 | element 9 |
| 18 | -300.5798 | 3.715 | air |  |
| 19 | -18.1606 | 1.5 | 1.77279 / 49.45 | element 10 |
| 20 | 341.6306 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.6251 | mm | 0.1545 | printed | Table 7 in text.md |
| f_2 | focal length | position 2 | 110.0014 | mm | 0.44 | printed | Table 7 in text.md |
| bf_1 | back focal distance | position 1 | 9.7235 | mm | 0.05 | printed | Table 7 in text.md |
| bf_2 | back focal distance | position 2 | 51.2989 | mm | 0.128 | printed | Table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 1.71300 for the index of element 5. It is 1.71700, the glass with the printed
  Abbe number of 48.04: with it all printed focal lengths and image distances follow to four digits.
- The table was read by an AI from the text of the patent and traced before it was taken.
