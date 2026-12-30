# Camera lens, 8 elements, 1 mm

- lens: US3994574A/embodiment-1
- source: US3994574A
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Wide-angle photographic lens system". It
has 8 elements with spherical surfaces only. The focal length is 1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.0826 behind surface 8, the middle of the space.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.1709 | 0.1294 | 1.6968 / 55.6 | element 1 |
| 2 | 3.8797 | 0.0039 | air |  |
| 3 | 1.4791 | 0.0388 | 1.6129 / 37 | element 2 |
| 4 | 0.3523 | 0.1321 | air |  |
| 5 | 1.7185 | 0.0388 | 1.6385 / 55.4 | element 3 |
| 6 | 0.5719 | 0.0859 | air |  |
| 7 | 0.7735 | 0.346 | 1.8052 / 25.4 | element 4 |
| 8 | infinity | 0.1652 | air |  |
| 9 | infinity | 0.1685 | 1.7292 / 54.7 | element 5 |
| 10 | -0.8416 | 0.0688 | 1.8052 / 25.4 | element 6 |
| 11 | 2.2341 | 0.0311 | air |  |
| 12 | -2.8951 | 0.0826 | 1.6968 / 55.6 | element 7 |
| 13 | -0.6002 | 0.0039 | air |  |
| 14 | -6.8742 | 0.0754 | 1.6968 / 55.6 | element 8 |
| 15 | -1.324 | 1.4446 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 1 in text.md |
| bf | paraxial focus from the last surface |  | 1.4446 | mm | 0.006 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the space behind surface 8 (the place of the stop) is printed as 0.0652 and
  taken as 0.1652. The focal length is then 0.9972 instead of 1.0324, and the printed image distance
  and the printed focal length of the first four elements follow.
- Stop: the text says that it is behind the first four elements. The middle of the space is taken.
- The table was read by an AI from the text of the patent and traced before it was taken.
