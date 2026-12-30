# Zoom lens, 13 elements, 35.9 to 101.42 mm

- lens: US4659188A/table-4
- source: US4659188A
- example: TABLE IV in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 35.9 to 101.42
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Vivitar Corporation from the patent "Zoom lens". It has 13 elements with spherical
surfaces only. The focal length is 35.9 to 101.42 mm. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 14.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | d6 | d13 | d16 | d26 |
|---|---|---|---|---|---|
| 1 | 35.9 | 0.5 | 10.79 | 10.77 | 48.46 |
| 2 | 54.93 | 9.65 | 7.07 | 5.34 | 53.89 |
| 3 | 85 | 17.79 | 2.84 | 1.43 | 57.8 |
| 4 | 101.42 | 20.76 | 0.6 | 0.7 | 58.53 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 97.471 | 2 | 1.805 / 25.5 | element 1 |
| 2 | 46.414 | 0.961 | air |  |
| 3 | 44.857 | 7.5 | 1.517 / 64.2 | element 2 |
| 4 | -204.325 | 0.1 | air |  |
| 5 | 33.332 | 5 | 1.658 / 50.9 | element 3 |
| 6 | 67.053 | d6 | air |  |
| 7 | 48.154 | 1.4 | 1.834 / 37.3 | element 4 |
| 8 | 16.552 | 9.047 | air |  |
| 9 | -29.301 | 1.2 | 1.773 / 49.6 | element 5 |
| 10 | 37.735 | 0.2 | air |  |
| 11 | 30.244 | 5.8 | 1.673 / 32.2 | element 6 |
| 12 | -13.65 | 1.2 | 1.773 / 49.6 | element 7 |
| 13 | -101.59 | d13 | air |  |
| 14 | infinity | 1.04 | air | stop |
| 15 | 651.451 | 2.5 | 1.834 / 37.3 | element 8 |
| 16 | -75.022 | d16 | air |  |
| 17 | 148.051 | 2.664 | 1.834 / 37.3 | element 9 |
| 18 | -59.655 | 0.1 | air |  |
| 19 | 17.272 | 3.6 | 1.517 / 64.2 | element 10 |
| 20 | 80.238 | 0.57 | air |  |
| 21 | -2295.605 | 6.06 | 1.785 / 26.1 | element 11 |
| 22 | 17.7 | 6.307 | air |  |
| 23 | 47.296 | 2 | 1.805 / 25.5 | element 12 |
| 24 | 28.126 | 0.931 | air |  |
| 25 | 29.714 | 6 | 1.517 / 64.2 | element 13 |
| 26 | -40.167 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.9 | mm | 0.008 | printed | TABLE IV in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 48.46 | mm | 0.9 | printed | TABLE IV in text.md |
| f_2 | focal length | position 2 | 54.93 | mm | 0.008 | printed | TABLE IV in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 53.89 | mm | 0.9 | printed | TABLE IV in text.md |
| f_3 | focal length | position 3 | 85 | mm | 0.008 | printed | TABLE IV in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 57.8 | mm | 0.9 | printed | TABLE IV in text.md |
| f_4 | focal length | position 4 | 101.42 | mm | 0.008 | printed | TABLE IV in text.md |
| bf_4 | paraxial focus from the last surface | position 4 | 58.53 | mm | 0.9 | printed | TABLE IV in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The indexes are printed with three decimals only.
- The back focal length of the short end is printed as 49.46. It is taken as 48.46: the front vertex
  distance minus the length of the lens is then the same as at the three other positions, and the
  calculated value is 48.68.
- The table was read by an AI from the text of the patent and traced before it was taken.
