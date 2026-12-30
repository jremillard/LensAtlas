# Telephoto lens, 11 elements, 98.5827 to 100.0148 mm

- lens: US4457595A/embodiment-2
- source: US4457595A
- example: Embodiment 2 in text.md
- type: telephoto lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 98.5827 to 100.0148
- half_field_deg: 5.1
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by Olympus Optical Co., Ltd. from the patent "Large relative aperture telephoto
lens system". It has 11 elements with spherical surfaces only. The focal length is 98.5827 to
100.0148 mm, with a half field of 5.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 14. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | half field (deg) | d8 | d11 | d14 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 100 | inf | 5.1 | 16.1901 | 3.5167 | 15.4577 | 35.46397 |
| 2 | 100.0148 | 3050 | not given | 17.6499 | 4.3414 | 12.3489 | 36.29057 |
| 3 | 98.5827 | 990 | not given | 21.4322 | 6.8157 | 5.268 | 37.15627 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 83.1647 | 6.8041 | 1.60311 / 60.7 | element 1 |
| 2 | -279.9293 | 0.2058 | air |  |
| 3 | 47.5582 | 7.4227 | 1.497 / 81.61 | element 2 |
| 4 | 172.7366 | 2.8866 | air |  |
| 5 | -543.0752 | 3.299 | 1.64769 / 33.8 | element 3 |
| 6 | 47.8211 | 2.4743 | air |  |
| 7 | 58.421 | 5.3608 | 1.497 / 81.61 | element 4 |
| 8 | -415.0663 | d8 | air |  |
| 9 | -80.3192 | 3.5876 | 1.7495 / 35.27 | element 5 |
| 10 | -42.4378 | 2.8866 | 1.51633 / 64.15 | element 6 |
| 11 | 53.9175 | d11 | air |  |
| 12 | 580.1772 | 3.5052 | 1.7859 / 44.18 | element 7 |
| 13 | -53.8577 | 2.4742 | 1.51823 / 58.96 | element 8 |
| 14 | 34.0644 | d14 | air |  |
| 15 | 54.0398 | 3.299 | 1.7725 / 49.66 | element 9 |
| 16 | -44.9532 | 1.2538 | air |  |
| 17 | -39.7583 | 1.2371 | 1.60342 / 38.01 | element 10 |
| 18 | 32.3847 | 2.8866 | 1.58913 / 60.97 | element 11 |
| 19 | -187.5967 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 100.0148 | mm | 0.4 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 98.5827 | mm | 0.394 | printed | Embodiment 2 in text.md |
| fg5 | focal length of component 5, surfaces 9 to 11 |  | -73.7 | mm | 0.15 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is counted from surface 1. With it the image lies at the same distance from
  surface 1 at all three settings: the lens is focused by moving the second and the third group
  inside.
- The F-number is part of an image in the text. The introduction speaks of F/2.0 and F/2.8.
- The table was read by an AI from the text of the patent and traced before it was taken.
