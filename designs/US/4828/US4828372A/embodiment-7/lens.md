# Zoom lens, 7 elements, 29.3 to 116.01 mm

- lens: US4828372A/embodiment-7
- source: US4828372A
- example: Illustrative Embodiment 7 (Table 13) in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 29.3 to 116.01
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Eastman Kodak Company from the patent "Wide-angle zoom lens". It has 7 elements with
spherical surfaces only. The focal length is 29.3 to 116.01 mm. The table gives 4 positions.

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

| position | focal length | d4 | d11 | d13 |
|---|---|---|---|---|
| 1 | 29.3 | 38.34 | 0.25 | 6.796491 |
| 2 | 50 | 17.51 | 12.86 | 6.909756 |
| 3 | 85 | 5.44 | 34.33 | 6.889408 |
| 4 | 116.01 | 0.89 | 53.27 | 6.638776 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2134.57 | 2 | 1.7725 / 49.6 | element 1 |
| 2 | 30.07 | 10.56 | air |  |
| 3 | 38.8 | 3.2 | 1.84666 / 23.8 | element 2 |
| 4 | 54.57 | d4 | air |  |
| 5 | 55.73 | 4.1 | 1.6935 / 53.3 | element 3 |
| 6 | -70.12 | 0.2 | air |  |
| 7 | 20.67 | 5.85 | 1.50137 / 56.3 | element 4 |
| 8 | -117.34 | 1 | 1.84666 / 23.8 | element 5 |
| 9 | 48.71 | 31.01 | air |  |
| 10 | -12.17 | 1.2 | 1.8042 / 46.5 | element 6 |
| 11 | -20.92 | d11 | air |  |
| 12 | 126.28 | 6.9 | 1.8061 / 40.7 | element 7 |
| 13 | -62.59 | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.3 | mm | 0.117 | printed | Illustrative Embodiment 7 (Table 13) in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Illustrative Embodiment 7 (Table 13) in text.md |
| f_3 | focal length | position 3 | 85 | mm | 0.34 | printed | Illustrative Embodiment 7 (Table 13) in text.md |
| f_4 | focal length | position 4 | 116.01 | mm | 0.464 | printed | Illustrative Embodiment 7 (Table 13) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The space d11 for the focal length 85 is printed as 32.33. With 34.33 the focal length is 84.97
  and the image keeps its place; with 32.33 it is 82.3.
- The patent also gives the free diameter of each surface; they are not copied here. The F-number is
  not printed.
- The last printed distance is 6.5 mm. The calculated image lies 6.64 to 6.91 mm behind the last
  surface.
- The table was read by an AI from the text of the patent and traced before it was taken.
