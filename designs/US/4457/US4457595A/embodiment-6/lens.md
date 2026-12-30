# Telephoto lens, 11 elements, 97.4664 to 100 mm

- lens: US4457595A/embodiment-6
- source: US4457595A
- example: Embodiment 6 in text.md
- type: telephoto lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 97.4664 to 100
- half_field_deg: 5.1
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by Olympus Optical Co., Ltd. from the patent "Large relative aperture telephoto
lens system". It has 11 elements with spherical surfaces only. The focal length is 97.4664 to 100
mm, with a half field of 5.1 degrees. The table gives 3 positions.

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
| 1 | 100 | inf | 5.1 | 14.2136 | 3.3715 | 18.4734 | 33.04868 |
| 2 | 99.2804 | 3050 | not given | 15.2907 | 4.1963 | 15.0454 | 34.57851 |
| 3 | 97.4664 | 990 | not given | 20.2491 | 3.3715 | 10.5827 | 34.90318 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72.7504 | 7.6289 | 1.60311 / 60.7 | element 1 |
| 2 | -245.9035 | 0.2019 | air |  |
| 3 | 47.2477 | 6.3918 | 1.497 / 81.61 | element 2 |
| 4 | 189.6996 | 3.0928 | air |  |
| 5 | -370.9012 | 3.0928 | 1.64769 / 33.8 | element 3 |
| 6 | 46.0426 | 2.8865 | air |  |
| 7 | 61.6026 | 5.1546 | 1.497 / 81.61 | element 4 |
| 8 | -657.3048 | d8 | air |  |
| 9 | -100.7518 | 3.5876 | 1.58144 / 40.75 | element 5 |
| 10 | -38.1598 | 2.8866 | 1.49831 / 65.03 | element 6 |
| 11 | 64.6174 | d11 | air |  |
| 12 | 496.334 | 3.5052 | 1.7725 / 49.66 | element 7 |
| 13 | -47.8045 | 2.4742 | 1.49831 / 65.03 | element 8 |
| 14 | 31.0905 | d14 | air |  |
| 15 | 68.4992 | 3.299 | 1.7725 / 49.66 | element 9 |
| 16 | -58.7903 | 1.2368 | air |  |
| 17 | -55.9273 | 1.2371 | 1.60342 / 38.01 | element 10 |
| 18 | 29.0038 | 2.8866 | 1.6968 / 55.52 | element 11 |
| 19 | -708.7012 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 99.2804 | mm | 0.397 | printed | Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 97.4664 | mm | 0.39 | printed | Embodiment 6 in text.md |
| fg5 | focal length of component 5, surfaces 9 to 11 |  | -87.5 | mm | 0.15 | printed | Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is counted from surface 1. With it the image lies at the same distance from
  surface 1 at all three settings: the lens is focused by moving the second and the third group
  inside.
- The F-number is part of an image in the text. The introduction speaks of F/2.0 and F/2.8.
- The table was read by an AI from the text of the patent and traced before it was taken.
