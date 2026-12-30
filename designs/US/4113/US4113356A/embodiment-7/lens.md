# Zoom lens, 18 elements, 16 to 192 mm

- lens: US4113356A/embodiment-7
- source: US4113356A
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16 to 192
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system with high zooming ratio".
It has 18 elements with spherical surfaces only. The focal length is 16 to 192 mm. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d15 | d18 | d33 |
|---|---|---|---|---|---|---|---|
| 1 | 16 | not given | not given | 4.9 | 63.64 | 2.16 | 39.45007 |
| 2 | 55.43 | not given | not given | 47.62 | 10.12 | 12.97 | 39.44951 |
| 3 | 192 | not given | not given | 68.41 | 0.13 | 2.16 | 39.69873 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 228.568 | 12 | 1.62041 / 60.27 |  |
| 2 | -337.332 | 0.2 | air |  |
| 3 | 185.586 | 10.5 | 1.62041 / 60.27 |  |
| 4 | -2299.385 | 3.5 | air |  |
| 5 | -265.738 | 3.5 | 1.80518 / 25.43 |  |
| 6 | 272.548 | 0.2 | air |  |
| 7 | 95.394 | 13 | 1.62041 / 60.27 |  |
| 8 | infinity | d8 | air |  |
| 9 | -155.89 | 1 | 1.8044 / 39.62 |  |
| 10 | 38.198 | 6 | air |  |
| 11 | 229.737 | 1 | 1.8044 / 39.62 |  |
| 12 | 28.44 | 5.8 | air |  |
| 13 | -78.1 | 1 | 1.51633 / 64.15 |  |
| 14 | 24.282 | 4 | 1.78472 / 25.71 |  |
| 15 | 749.063 | d15 | air |  |
| 16 | -37.564 | 1.1 | 1.51823 / 58.96 |  |
| 17 | 29.822 | 2.8 | 1.54072 / 47.2 |  |
| 18 | infinity | d18 | air |  |
| 19 | 264.493 | 3.2 | 1.48749 / 70.15 |  |
| 20 | -48.649 | 0.2 | air |  |
| 21 | 85.125 | 2.8 | 1.48749 / 70.15 |  |
| 22 | -218.244 | 0.432 | air |  |
| 23 | 92.597 | 3 | 1.47069 / 67.39 |  |
| 24 | -1883.862 | 0.4 | air |  |
| 25 | 34.572 | 7 | 1.47069 / 67.39 |  |
| 26 | -51.651 | 2 | 1.8061 / 40.92 |  |
| 27 | 120.011 | 17 | air |  |
| 28 | 88.087 | 2 | 1.80518 / 25.43 |  |
| 29 | 33.076 | 3 | air |  |
| 30 | 152.63 | 5 | 1.47069 / 67.39 |  |
| 31 | -45.103 | 0.3 | air |  |
| 32 | 32.127 | 5 | 1.47069 / 67.39 |  |
| 33 | -560.551 | d33 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16 | mm | 0.064 | printed | embodiment 7 in text.md |
| f_2 | focal length | position 2 | 55.43 | mm | 0.222 | printed | embodiment 7 in text.md |
| f_3 | focal length | position 3 | 192 | mm | 0.768 | printed | embodiment 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: space 7 is printed 1.3. With 13, as in embodiments 5 and 6, the focal lengths
  come out within 0.3 percent (14.6 instead of 16 as printed) and the image stays at one place.
- The focal length of the fourth group is printed 50.684. The table gives 50.864, which is also the
  value of embodiments 5, 6 and 8.
- The other printed focal lengths of the groups, 118, -20, -76.8 and 55.709 mm, follow from the
  table within 0.1 percent.
- The table was read by an AI from the text of the patent and traced before it was taken.
