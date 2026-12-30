# Telephoto lens, 11 elements, 98.7274 to 100.1402 mm

- lens: US4457595A/embodiment-1
- source: US4457595A
- example: Embodiment 1 in text.md
- type: telephoto lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 98.7274 to 100.1402
- half_field_deg: 5.1
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by Olympus Optical Co., Ltd. from the patent "Large relative aperture telephoto
lens system". It has 11 elements with spherical surfaces only. The focal length is 98.7274 to
100.1402 mm, with a half field of 5.1 degrees. The table gives 3 positions.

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
| 1 | 100 | inf | 5.1 | 14.4594 | 4.9616 | 14.8416 | 35.46343 |
| 2 | 100.1402 | 3050 | not given | 15.8887 | 5.7852 | 11.7612 | 36.29038 |
| 3 | 98.7274 | 990 | not given | 19.8499 | 7.0214 | 5.7373 | 37.1374 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 84.4449 | 5.7732 | 1.60311 / 60.7 | element 1 |
| 2 | -274.921 | 0.2058 | air |  |
| 3 | 46.2913 | 8.2474 | 1.497 / 81.61 | element 2 |
| 4 | 318.5034 | 2.8866 | air |  |
| 5 | -735.4117 | 3.299 | 1.64769 / 33.8 | element 3 |
| 6 | 43.7536 | 1.2367 | air |  |
| 7 | 52.4491 | 6.1856 | 1.497 / 81.61 | element 4 |
| 8 | 584.2215 | d8 | air |  |
| 9 | -78.4683 | 2.8866 | 1.7859 / 44.18 | element 5 |
| 10 | -41.7171 | 2.8866 | 1.51823 / 58.96 | element 6 |
| 11 | 51.8208 | d11 | air |  |
| 12 | 433.999 | 3.299 | 1.7495 / 35.27 | element 7 |
| 13 | -55.2372 | 2.4742 | 1.51633 / 64.15 | element 8 |
| 14 | 33.7825 | d14 | air |  |
| 15 | 56.4859 | 3.299 | 1.7725 / 49.66 | element 9 |
| 16 | -47.7808 | 1.2538 | air |  |
| 17 | -42.325 | 1.2371 | 1.60342 / 38.01 | element 10 |
| 18 | 29.2522 | 2.8866 | 1.58913 / 60.97 | element 11 |
| 19 | -127.8522 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 100.1402 | mm | 0.401 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 98.7274 | mm | 0.395 | printed | Embodiment 1 in text.md |
| fg5 | focal length of component 5, surfaces 9 to 11 |  | -72.9 | mm | 0.15 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is counted from surface 1. With it the image lies at the same distance from
  surface 1 at all three settings: the lens is focused by moving the second and the third group
  inside.
- The F-number is part of an image in the text. The introduction speaks of F/2.0 and F/2.8.
- The table was read by an AI from the text of the patent and traced before it was taken.
