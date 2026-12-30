# Camera lens, 7 elements, 5.746 mm

- lens: US11988896B2/example-1
- source: US11988896B2
- example: Example 1, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.746
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system
including seven lenses of +-+--+- refractive powers". It has 7 elements with spherical surfaces
only. The focal length is 5.746 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.28041 | 0.938587 | 1.5462 / 55.96 | element 1 |
| 2 | 9.25794 | 0.0462435 | air |  |
| 3 | 6.71524 | 0.273305 | 1.6769 / 19.24 | element 2 |
| 4 | 3.91701 | 0.463051 | air |  |
| 5 | -36.8655 | 0.365451 | 1.5704 / 37.36 | element 3 |
| 6 | -15.2053 | 0.208521 | air |  |
| 7 | 274.567 | 0.29276 | 1.6769 / 19.24 | element 4 |
| 8 | 20.2197 | 0.532776 | air |  |
| 9 | 13.5185 | 0.431686 | 1.5704 / 37.36 | element 5 |
| 10 | 9.49223 | 0.394963 | air |  |
| 11 | 2.79911 | 0.803752 | 1.5366 / 55.69 | element 6 |
| 12 | 22.2452 | 0.648331 | air |  |
| 13 | 10.4071 | 0.5 | 1.5366 / 55.69 | element 7 |
| 14 | 1.96429 | 0.321401 | air |  |
| 15 | infinity | 0.21 | 1.5183 / 64.2 |  |
| 16 | infinity | 0.5697843 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.74564 | mm | 0.023 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
