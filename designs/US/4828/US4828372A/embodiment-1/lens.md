# Zoom lens, 10 elements, 29.3 to 116 mm

- lens: US4828372A/embodiment-1
- source: US4828372A
- example: Illustrative Embodiment 1 (Table 1) in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 29.3 to 116
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Eastman Kodak Company from the patent "Wide-angle zoom lens". It has 10 elements with
spherical surfaces only. The focal length is 29.3 to 116 mm. The table gives 4 positions.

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

| position | focal length | d6 | d16 | d18 |
|---|---|---|---|---|
| 1 | 29.3 | 42.34 | 0.25 | 6.721328 |
| 2 | 50 | 19.32 | 12.2 | 6.767333 |
| 3 | 85 | 5.91 | 32.49 | 6.752225 |
| 4 | 116 | 0.89 | 50.66 | 6.14657 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 136.35 | 1.8 | 1.7725 / 49.6 | element 1 |
| 2 | 26.31 | 11.06 | air |  |
| 3 | -72.81 | 1.78 | 1.48749 / 70.4 | element 2 |
| 4 | -234.33 | 0.1 | air |  |
| 5 | 47.7 | 3.04 | 1.84666 / 23.8 | element 3 |
| 6 | 99.09 | d6 | air |  |
| 7 | 42.53 | 4.35 | 1.6935 / 53.3 | element 4 |
| 8 | -79.82 | 0.2 | air |  |
| 9 | 24.54 | 5.65 | 1.48749 / 70.4 | element 5 |
| 10 | -78.48 | 1 | 1.84666 / 23.8 | element 6 |
| 11 | 58.17 | 24 | air |  |
| 12 | -26243.13 | 6 | 1.593 / 35.3 | element 7 |
| 13 | -16.34 | 1.04 | 1.8042 / 46.5 | element 8 |
| 14 | -42.83 | 3.65 | air |  |
| 15 | -15.01 | 1.2 | 1.7725 / 49.6 | element 9 |
| 16 | -37.33 | d16 | air |  |
| 17 | 675.43 | 6 | 1.52249 / 59.5 | element 10 |
| 18 | -50.95 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.3 | mm | 0.117 | printed | Illustrative Embodiment 1 (Table 1) in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Illustrative Embodiment 1 (Table 1) in text.md |
| f_3 | focal length | position 3 | 85 | mm | 0.34 | printed | Illustrative Embodiment 1 (Table 1) in text.md |
| f_4 | focal length | position 4 | 116 | mm | 0.464 | printed | Illustrative Embodiment 1 (Table 1) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first space d6 is printed as 43.34. With 42.34 the focal length is 29.33 (printed 29.3) and
  the image keeps its place; with 43.34 it is 28.90.
- The patent also gives the free diameter of each surface; they are not copied here. The F-number is
  not printed.
- The last printed distance is 6.5 mm. The calculated image lies 6.15 to 6.77 mm behind the last
  surface.
- The table was read by an AI from the text of the patent and traced before it was taken.
