# Zoom lens, 9 elements, 100 to 186.5 mm

- lens: US4730907A/embodiment-2
- source: US4730907A
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 186.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact zoom lens system". It has 9
elements with spherical surfaces only. The focal length is 100 to 186.5 mm. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 9. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d6 | d15 | d17 |
|---|---|---|---|---|
| 1 | 100 | 62.07 | 7.95 | 108.1703 |
| 2 | 138 | 26.82 | 34.53 | 106.6108 |
| 3 | 186.5 | 2.74 | 66.09 | 107.0347 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 104.173 | 4.14 | 1.694 / 53.2 | element 1 |
| 2 | 45.889 | 20.98 | air |  |
| 3 | -135.296 | 3.59 | 1.697 / 55.5 | element 2 |
| 4 | -210.1786 | 0.28 | air |  |
| 5 | 57.556 | 6.9 | 1.74 / 28.3 | element 3 |
| 6 | 70.641 | d6 | air |  |
| 7 | 67.193 | 9.56 | 1.62 / 60.3 | element 4 |
| 8 | -256.466 | 6.35 | air |  |
| 9 | 60.207 | 12.61 | 1.62 / 60.3 | element 5 |
| 10 | -126.391 | 2.72 | 1.722 / 29.2 | element 6 |
| 11 | -1279.487 | 2.99 | air |  |
| 12 | -95.4327 | 2.7 | 1.834 / 37.2 | element 7 |
| 13 | 54.758 | 5.52 | air |  |
| 14 | -182.709 | 5.96 | 1.723 / 38 | element 8 |
| 15 | -54.119 | d15 | air |  |
| 16 | -86.957 | 4.14 | 1.501 / 56.4 | element 9 |
| 17 | -87.15 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 138 | mm | 0.552 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 186.5 | mm | 0.746 | printed | Embodiment 2 in text.md |
| f_g1 | focal length, surfaces 1 to 6 |  | -139.077 | mm | 0.5563 | printed | lens table of Embodiment 2 in text.md |
| f_g2 | focal length, surfaces 7 to 15 |  | 91.301 | mm | 0.3652 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The indices are printed with three decimals only. That explains why the focal lengths come out 0.4
  to 0.6 % longer than the printed ones.
- The calculated focal lengths are 0.4 to 0.6 % above the printed ones. In this example the patent
  prints the indices with three decimals only, which explains the difference.
- Stop: the text says that the cemented doublet, which begins with surface 9, is just behind the
  stop.
- The table was read by an AI from the text of the patent and traced before it was taken.
