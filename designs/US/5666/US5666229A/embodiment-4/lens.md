# Zoom lens for a compact camera, 10 elements, 38.6 to 110.5 mm, f/3.9 to 8.2

- lens: US5666229A/embodiment-4
- source: US5666229A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.6 to 110.5
- f_number: 3.9 to 8.2
- half_field_deg: 29.3 to 10.7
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
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 | d14 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 38.6 | 3.9 | 29.3 | 2.2205 | 4.1854 | 3.8371 | 16.3596 | 9.4369 |
| 2 | 62.9 | 5.4 | 18.2 | 9.1257 | 3.1234 | 4.8531 | 9.4545 | 24.6236 |
| 3 | 110.5 | 8.2 | 10.7 | 15.4425 | 1.8675 | 6.1089 | 3.1378 | 51.6241 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.9859 | 1.507 | 1.80518 / 25.35 | element 1 |
| 2 | 20.1446 | 0.628 | air |  |
| 3 | 19.4694 | 4.144 | 1.51680 / 64.10 | element 2 |
| 4 | -164.8769 | d4 | air |  |
| 5 | -24.9301 | 1.256 | 1.79668 / 45.37 | element 3 |
| 6 | 14.1751 | 0.628 | air |  |
| 7 | 15.148 | 2.386 | 1.80518 / 25.35 | element 4 |
| 8 | 87.3709 | 1.256 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 217.2342 | 2.512 | 1.77279 / 49.45 | element 5 |
| 11 | -36.1502 | d11 | air |  |
| 12 | 59.3532 | 4.395 | 1.51860 / 69.98 | element 6 |
| 13 | -10.1461 | 1.507 | 1.80518 / 25.35 | element 7 |
| 14 | -17.1456 | d14 | air |  |
| 15 | -46.1922 | 3.14 | 1.80518 / 25.35 | element 8 |
| 16 | -20.0451 | 0.251 | air |  |
| 17 | -29.922 | 1.381 | 1.84042 / 43.35 | element 9 |
| 18 | -59.5239 | 3.893 | air |  |
| 19 | -16.177 | 1.507 | 1.77279 / 49.45 | element 10 |
| 20 | -12191.7519 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.6 | mm | 0.1544 | printed | Table 4 in text.md |
| f_2 | focal length | position 2 | 62.9 | mm | 0.2516 | printed | Table 4 in text.md |
| f_3 | focal length | position 3 | 110.5 | mm | 0.442 | printed | Table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 1.00000 for the index of the last element. It is 1.77279, the glass that has the
  same Abbe number, 49.45, in nearly all other tables.
- The lines for the focal length and the image distance (38.7551, 62.8096, 110.5334 and 7.4599,
  24.4018, 53.4252) are the same as in table 3 and do not belong to this lens. The head of the table
  prints 38.6, 62.9 and 110.5, and this fits. The image distances here are calculated.
- The patent prints values of its conditions, and from them follow the focal lengths of the lens
  groups. For the first, second and fifth group they agree with the table to three digits.
- The spaces d9 and d11 of position 1 add up to 0.046 mm more than at the other positions. One of
  them may have a small misprint. They are kept as printed.
- The patent does not print the distance of the image. The last thickness is calculated: 9.437,
  24.624, 51.624 mm at the 3 positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
