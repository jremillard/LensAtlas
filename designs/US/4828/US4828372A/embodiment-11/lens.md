# Zoom lens, 8 elements, 36.5 to 67.51 mm

- lens: US4828372A/embodiment-11
- source: US4828372A
- example: Illustrative Embodiment 11 (Table 21) in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.5 to 67.51
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Eastman Kodak Company from the patent "Wide-angle zoom lens". It has 8 elements with
spherical surfaces only. The focal length is 36.5 to 67.51 mm. The table gives 3 positions.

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

| position | focal length | d6 | d11 | d15 |
|---|---|---|---|---|
| 1 | 36.5 | 6.82 | 12.16 | 25.21737 |
| 2 | 50 | 3.31 | 10.76 | 37.06276 |
| 3 | 67.51 | 0.75 | 10.16 | 51.27713 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.6 | 1.2 | 1.8042 / 46.5 | element 1 |
| 2 | 16.05 | 6.5 | air |  |
| 3 | -16.92 | 1 | 1.48749 / 70.4 | element 2 |
| 4 | 109.03 | 0.1 | air |  |
| 5 | 47.35 | 2.1 | 1.84666 / 23.8 | element 3 |
| 6 | -168.03 | d6 | air |  |
| 7 | 31.27 | 3.5 | 1.48749 / 70.4 | element 4 |
| 8 | -29.77 | 0.2 | air |  |
| 9 | 19.77 | 5.5 | 1.48749 / 70.4 | element 5 |
| 10 | -18.38 | 1 | 1.84666 / 23.8 | element 6 |
| 11 | -115.89 | d11 | air |  |
| 12 | -56.4 | 2 | 1.72825 / 28.3 | element 7 |
| 13 | -17.84 | 4.48 | air |  |
| 14 | -10.81 | 1.2 | 1.835 / 43 | element 8 |
| 15 | -25.8 | d15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.5 | mm | 0.146 | printed | Illustrative Embodiment 11 (Table 21) in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Illustrative Embodiment 11 (Table 21) in text.md |
| f_3 | focal length | position 3 | 67.51 | mm | 0.27 | printed | Illustrative Embodiment 11 (Table 21) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The space d11 is made of the 5.5 mm that the lens table has more than the zoom table (12.16
  against 6.66, probably up to the stop) and the printed variable space.
- The patent also gives the free diameter of each surface; they are not copied here. The F-number is
  not printed.
- The last printed distance is 25, 36.84, 51.35 mm. The calculated image lies 25.22 to 51.28 mm
  behind the last surface.
- The table was read by an AI from the text of the patent and traced before it was taken.
