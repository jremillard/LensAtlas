# Zoom lens, 9 elements, 29.29 to 116.06 mm

- lens: US4828372A/embodiment-8
- source: US4828372A
- example: Illustrative Embodiment 8 (Table 15) in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 29.29 to 116.06
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Eastman Kodak Company from the patent "Wide-angle zoom lens". It has 9 elements with
spherical surfaces only. The focal length is 29.29 to 116.06 mm. The table gives 4 positions.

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

| position | focal length | d6 | d15 | d17 |
|---|---|---|---|---|
| 1 | 29.29 | 41.11 | 0.25 | 6.976462 |
| 2 | 49.99 | 18.75 | 13.08 | 7.045928 |
| 3 | 85.01 | 5.77 | 34.91 | 6.998683 |
| 4 | 116.06 | 0.9 | 54.29 | 6.552524 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 178.81 | 2.2 | 1.7725 / 49.6 | element 1 |
| 2 | 27.07 | 10.57 | air |  |
| 3 | -97.04 | 2 | 1.48749 / 70.4 | element 2 |
| 4 | 356.84 | 0.1 | air |  |
| 5 | 51.05 | 3.25 | 1.84666 / 23.8 | element 3 |
| 6 | 165.03 | d6 | air |  |
| 7 | 44.49 | 4.45 | 1.6935 / 53.3 | element 4 |
| 8 | -74.6 | 0.2 | air |  |
| 9 | 24.56 | 5.75 | 1.48749 / 70.4 | element 5 |
| 10 | -72.47 | 1 | 1.84666 / 23.8 | element 6 |
| 11 | 55.97 | 26 | air |  |
| 12 | -145.36 | 3.96 | 1.84666 / 23.8 | element 7 |
| 13 | -58.17 | 4.73 | air |  |
| 14 | -14.72 | 1.2 | 1.8042 / 46.5 | element 8 |
| 15 | -36.76 | d15 | air |  |
| 16 | 128.47 | 6.9 | 1.62004 / 36.3 | element 9 |
| 17 | -60.92 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.29 | mm | 0.117 | printed | Illustrative Embodiment 8 (Table 15) in text.md |
| f_2 | focal length | position 2 | 49.99 | mm | 0.2 | printed | Illustrative Embodiment 8 (Table 15) in text.md |
| f_3 | focal length | position 3 | 85.01 | mm | 0.34 | printed | Illustrative Embodiment 8 (Table 15) in text.md |
| f_4 | focal length | position 4 | 116.06 | mm | 0.464 | printed | Illustrative Embodiment 8 (Table 15) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of the last surface is printed as 60.92; the minus sign is missing. With -60.92 all
  four focal lengths follow to 0.1 percent, with +60.92 they are 17 percent off. A last surface
  curved like this is also what the text and the other embodiments have.
- The patent also gives the free diameter of each surface; they are not copied here. The F-number is
  not printed.
- The last printed distance is 6.78 mm. The calculated image lies 6.55 to 7.05 mm behind the last
  surface.
- The table was read by an AI from the text of the patent and traced before it was taken.
