# Camera lens, 13 elements, 100 mm

- lens: US3966306A/table-1
- source: US3966306A
- example: Table 1 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Large aperture super wide
angle lens". It has 13 elements with spherical surfaces only. The focal length is 100 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 256.3 | 6.5 | 1.6031 / 60.7 | element 1 |
| 2 | 121.6 | 47.4 | air |  |
| 3 | 253.9 | 14.1 | 1.741 / 52.7 | element 2 |
| 4 | 125.8 | 57.4 | air |  |
| 5 | 783.8 | 22.9 | 1.6258 / 35.7 | element 3 |
| 6 | -430.9 | 6.1 | air |  |
| 7 | 211.3 | 9.3 | 1.816 / 46.8 | element 4 |
| 8 | 119.7 | 16.4 | air |  |
| 9 | 277.8 | 8.1 | 1.5473 / 53.6 | element 5 |
| 10 | 119.3 | 43.2 | 1.72 / 50.3 | element 6 |
| 11 | -100.4 | 12.6 | 1.5613 / 45.2 | element 7 |
| 12 | 5113.5 | 0.5 | air |  |
| 13 | 89.6 | 8.1 | 1.6968 / 56.5 | element 8 |
| 14 | 47.6 | 20.5 | air |  |
| 15 | infinity | 4.3 | 1.5168 / 64.2 | filter |
| 16 | infinity | 0 | air |  |
| 17 | 455.8 | 10.3 | 1.8051 / 25.4 | element 9 |
| 18 | -249.8 | 9.9 | air |  |
| 19 | -834.6 | 57.2 | 1.4645 / 66 | element 10 |
| 20 | -66.9 | 0.5 | air |  |
| 21 | -201.9 | 5.4 | 1.8051 / 25.4 | element 11 |
| 22 | 157.9 | 11.1 | air |  |
| 23 | -1167.6 | 25.5 | 1.4645 / 66 | element 12 |
| 24 | -95.6 | 0.5 | air |  |
| 25 | 10629.3 | 18.9 | 1.6204 / 60.3 | element 13 |
| 26 | -209 | 197.8712 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Table 1 in text.md |
| f_a | focal length of the first three lenses | surfaces 1 to 6 | -401.4 | mm | 2 | printed | text.md, Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the thickness of the filter, but not its index. Used: 1.5168 (plain crown glass).
- The table prints the filter thickness beside the space d14. It comes in addition to this space;
  then the focal length is the printed one. The filter is put directly in front of surface r15; its
  exact place does not matter much.
- The focal length of the first two lenses is printed as 171.5, without its minus sign (condition 1
  of the patent needs a negative one). Calculated: -171.5.
- The table was read by an AI from the text of the patent and traced before it was taken.
