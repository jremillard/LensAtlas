# Zoom projection lens, 15 elements, focal length 1 to 1.49, f/2.5

- lens: US7672062B2/example-5
- source: US7672062B2
- example: Table 5 in text.md
- type: zoom projection lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.49
- f_number: 2.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Fujinon for a projector. The rows run from the screen side to the display.
It has 15 elements with spherical surfaces only. The focal length is 1 to 1.49 at f/2.5. The last
block of glass stands for the prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d6 | d12 | d16 | d18 | d33 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.5 | 0.2217 | 1.9763 | 0.1971 | 0.3679 | -0.0001091969 |
| 2 | 1.27 | 2.5 | 0.8851 | 1.422 | 0.2693 | 0.1865 | -9.68036e-05 |
| 3 | 1.49 | 2.5 | 1.2881 | 1.0495 | 0.2876 | 0.1378 | -0.0001028316 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.5756 | 0.1479 | 1.80518 / 25.4 | element 1 |
| 2 | 3.8294 | 0.6755 | air |  |
| 3 | 12.7237 | 0.3868 | 1.51633 / 64.1 | element 2 |
| 4 | -40.4661 | 0.0099 | air |  |
| 5 | 3.5349 | 0.733 | 1.713 / 53.9 | element 3 |
| 6 | -181.2686 | d6 | air |  |
| 7 | 3.3393 | 0.0936 | 1.497 / 81.5 | element 4 |
| 8 | 1.4274 | 0.5457 | air |  |
| 9 | -7.5781 | 0.0838 | 1.497 / 81.5 | element 5 |
| 10 | 1.3799 | 0.201 | air |  |
| 11 | 1.4489 | 0.2412 | 1.804 / 46.6 | element 6 |
| 12 | 2.2745 | d12 | air |  |
| 13 | -1.8532 | 0.0559 | 1.7725 / 49.6 | element 7 |
| 14 | 1.8532 | 0.1969 | air |  |
| 15 | 3.2894 | 0.1584 | 1.80518 / 25.4 | element 8 |
| 16 | -3.2894 | d16 | air |  |
| 17 | 16.0738 | 0.1271 | 1.5168 / 64.2 | element 9 |
| 18 | -4.8045 | d18 | air |  |
| 19 | infinity | 1.1548 | air | stop |
| 20 | -16.9852 | 0.0953 | 1.83481 / 42.7 | element 10 |
| 21 | 2.9268 | 0.0815 | air |  |
| 22 | 3.7685 | 0.2815 | 1.497 / 81.5 | element 11 |
| 23 | -2.5788 | 0.0099 | air |  |
| 24 | 6.1265 | 0.3556 | 1.497 / 81.5 | element 12 |
| 25 | -1.6502 | 0.1027 | air |  |
| 26 | -1.6337 | 0.0789 | 1.64769 / 33.8 | element 13 |
| 27 | -15.483 | 0.0099 | air |  |
| 28 | 8.8299 | 0.2531 | 1.497 / 81.5 | element 14 |
| 29 | -3.5314 | 0.0099 | air |  |
| 30 | 3.9468 | 0.2665 | 1.497 / 81.5 | element 15 |
| 31 | -5.0928 | 0.6861 | air |  |
| 32 | infinity | 2.95 | 1.51633 / 64.1 | glass block or cover glass |
| 33 | infinity | d33 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 5 in text.md |
| f_2 | focal length | position 2 | 1.27 | mm | 0.00508 | printed | Table 5 in text.md |
| f_3 | focal length | position 3 | 1.49 | mm | 0.00596 | printed | Table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are printed for a focal length of 1. They are kept as printed.
- The text gives the F-number: it stays the same over the whole zoom range. The field is not given.
- Radius of surface 15: the patent prints 32.894, used is 3.2894, the same as surface 16 with the
  other sign. Only then the three printed focal lengths come out and the image stays in place.
- The table was read by an AI from the text of the patent and traced before it was taken.
