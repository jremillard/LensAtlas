# Camera lens, 13 elements, 100 mm

- lens: US3966306A/table-2
- source: US3966306A
- example: Table 2 in text.md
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
| 1 | 234.4 | 6.5 | 1.6031 / 60.7 | element 1 |
| 2 | 115.9 | 48.9 | air |  |
| 3 | 281.5 | 14.1 | 1.734 / 51.5 | element 2 |
| 4 | 121.9 | 56.5 | air |  |
| 5 | 600.7 | 27.6 | 1.62 / 36.3 | element 3 |
| 6 | -416.3 | 7.1 | air |  |
| 7 | 205.1 | 9.3 | 1.7995 / 42.2 | element 4 |
| 8 | 129.4 | 14.5 | air |  |
| 9 | 280.4 | 8.1 | 1.5523 / 63.7 | element 5 |
| 10 | 111.9 | 42.1 | 1.72 / 50.3 | element 6 |
| 11 | -101.4 | 12.6 | 1.5613 / 45.2 | element 7 |
| 12 | -13184.4 | 0.5 | air |  |
| 13 | 102 | 6.4 | 1.72 / 50.3 | element 8 |
| 14 | 47.5 | 16.9 | air |  |
| 15 | infinity | 4.3 | 1.5168 / 64.2 | filter |
| 16 | infinity | 0 | air |  |
| 17 | 485.3 | 11.7 | 1.8051 / 25.4 | element 9 |
| 18 | -264.1 | 9.9 | air |  |
| 19 | -5686.1 | 62.1 | 1.4645 / 66 | element 10 |
| 20 | -66.7 | 0.5 | air |  |
| 21 | -273.7 | 6.5 | 1.8051 / 25.4 | element 11 |
| 22 | 151 | 14.6 | air |  |
| 23 | -725 | 23.4 | 1.4645 / 66 | element 12 |
| 24 | -100 | 0.5 | air |  |
| 25 | -3616.9 | 18.7 | 1.6204 / 60.3 | element 13 |
| 26 | -200.9 | 200.0818 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the thickness of the filter, but not its index. Used: 1.5168 (plain crown glass).
- The table prints the filter thickness beside the space d14. It comes in addition to this space;
  then the focal length is the printed one. The filter is put directly in front of surface r15; its
  exact place does not matter much.
- The printed focal lengths of the first two and the first three lenses are -161.8 and -407.1. From
  the table they are -157.0 and -394.9. The focal length of the whole lens agrees.
- The table was read by an AI from the text of the patent and traced before it was taken.
