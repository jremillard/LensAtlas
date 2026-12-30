# Camera lens, 6 elements, 4.874 mm

- lens: US10302904B2/example-3
- source: US10302904B2
- example: Example 3, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.874
- f_number: not given
- half_field_deg: 39.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 6 elements with spherical surfaces only. The focal length is 4.874 mm, with a half field of 39.4
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.0526 behind surface 2, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 39.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.6967 | 0.7664 | 1.546 / 56.11 | element 1 |
| 2 | 9.3957 | 0.1052 | air |  |
| 3 | -17.4231 | 0.2307 | 1.667 / 20.35 | element 2 |
| 4 | 7.0505 | 0.1466 | air |  |
| 5 | 4.3247 | 0.3351 | 1.656 / 20.35 | element 3 |
| 6 | 5.8699 | 0.3023 | air |  |
| 7 | -28.9448 | 0.457 | 1.546 / 56.11 | element 4 |
| 8 | -22.876 | 0.4661 | air |  |
| 9 | 104.5584 | 0.6603 | 1.656 / 20.35 | element 5 |
| 10 | 12.1587 | 0.1362 | air |  |
| 11 | 2.4 | 0.8006 | 1.536 / 55.66 | element 6 |
| 12 | 1.8708 | 0.21 | air |  |
| 13 | 0.21 | 1.518 | air |  |
| 14 | 0.7757 | -0.603045 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.874 | mm | 0.0195 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
