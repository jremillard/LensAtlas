# Telephoto lens, 11 elements, 97.9641 to 100 mm

- lens: US4457595A/embodiment-7
- source: US4457595A
- example: Embodiment 7 in text.md
- type: telephoto lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 97.9641 to 100
- half_field_deg: 5.1
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by Olympus Optical Co., Ltd. from the patent "Large relative aperture telephoto
lens system". It has 11 elements with spherical surfaces only. The focal length is 97.9641 to 100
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
| 1 | 100 | inf | 5.1 | 14.2425 | 3.353 | 17.7216 | 33.66938 |
| 2 | 99.7843 | 3050 | not given | 15.4313 | 4.1777 | 14.4709 | 34.90671 |
| 3 | 97.9641 | 990 | not given | 20.2231 | 3.353 | 9.6792 | 35.72771 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.7809 | 7.4227 | 1.60311 / 60.7 | element 1 |
| 2 | -294.1265 | 0.2018 | air |  |
| 3 | 46.7129 | 6.8041 | 1.497 / 81.61 | element 2 |
| 4 | 165.2799 | 2.8866 | air |  |
| 5 | -430.2552 | 3.299 | 1.64769 / 33.8 | element 3 |
| 6 | 41.6846 | 2.4741 | air |  |
| 7 | 57.1426 | 5.3608 | 1.497 / 81.61 | element 4 |
| 8 | -1693.4893 | d8 | air |  |
| 9 | -92.0511 | 3.5876 | 1.8044 / 39.58 | element 5 |
| 10 | -46.4336 | 2.8866 | 1.51633 / 64.15 | element 6 |
| 11 | 70.1068 | d11 | air |  |
| 12 | 587.6749 | 3.5052 | 1.7495 / 35.27 | element 7 |
| 13 | -51.8366 | 2.4742 | 1.51454 / 54.69 | element 8 |
| 14 | 29.6134 | d14 | air |  |
| 15 | 48.4709 | 3.299 | 1.7725 / 49.66 | element 9 |
| 16 | -56.7397 | 1.2367 | air |  |
| 17 | -51.4269 | 1.2371 | 1.60342 / 38.01 | element 10 |
| 18 | 27.7018 | 2.8866 | 1.58913 / 60.97 | element 11 |
| 19 | -366.8054 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 99.7843 | mm | 0.399 | printed | Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 97.9641 | mm | 0.392 | printed | Embodiment 7 in text.md |
| fg5 | focal length of component 5, surfaces 9 to 11 |  | -100.5 | mm | 0.15 | printed | Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is counted from surface 1. With it the image lies at the same distance from
  surface 1 at all three settings: the lens is focused by moving the second and the third group
  inside.
- The F-number is part of an image in the text. The introduction speaks of F/2.0 and F/2.8.
- The table was read by an AI from the text of the patent and traced before it was taken.
