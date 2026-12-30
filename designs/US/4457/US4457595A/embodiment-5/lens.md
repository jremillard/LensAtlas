# Telephoto lens, 11 elements, 98.6202 to 100 mm

- lens: US4457595A/embodiment-5
- source: US4457595A
- example: Embodiment 5 in text.md
- type: telephoto lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 98.6202 to 100
- half_field_deg: 5.1
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by Olympus Optical Co., Ltd. from the patent "Large relative aperture telephoto
lens system". It has 11 elements with spherical surfaces only. The focal length is 98.6202 to 100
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
| 1 | 100 | inf | 5.1 | 14.2165 | 3.3732 | 18.1452 | 33.38047 |
| 2 | 99.9926 | 3050 | not given | 15.9715 | 3.7856 | 15.3584 | 34.00195 |
| 3 | 98.6202 | 1030 | not given | 20.1703 | 4.6103 | 9.7171 | 34.62781 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.1487 | 7.4227 | 1.60311 / 60.7 | element 1 |
| 2 | -304.2733 | 0.2021 | air |  |
| 3 | 45.9101 | 6.7216 | 1.497 / 81.61 | element 2 |
| 4 | 232.0865 | 3.0928 | air |  |
| 5 | -777.1552 | 3.0928 | 1.6398 / 34.48 | element 3 |
| 6 | 39.8462 | 2.8863 | air |  |
| 7 | 52.5987 | 5.0309 | 1.497 / 81.61 | element 4 |
| 8 | 573.854 | d8 | air |  |
| 9 | -100.2201 | 3.5876 | 1.734 / 51.49 | element 5 |
| 10 | -51.9273 | 2.8866 | 1.4645 / 65.94 | element 6 |
| 11 | 75.8864 | d11 | air |  |
| 12 | 670.3402 | 3.5052 | 1.68893 / 31.08 | element 7 |
| 13 | -71.3273 | 2.4742 | 1.49831 / 65.03 | element 8 |
| 14 | 30.9974 | d14 | air |  |
| 15 | 76.0739 | 3.0928 | 1.7725 / 49.66 | element 9 |
| 16 | -39.7415 | 1.2372 | air |  |
| 17 | -36.8061 | 1.2371 | 1.60342 / 38.01 | element 10 |
| 18 | 28.3367 | 3.0928 | 1.6779 / 55.33 | element 11 |
| 19 | -232.171 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 99.9926 | mm | 0.4 | printed | Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 98.6202 | mm | 0.394 | printed | Embodiment 5 in text.md |
| fg5 | focal length of component 5, surfaces 9 to 11 |  | -120.6 | mm | 0.15 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is counted from surface 1. With it the image lies at the same distance from
  surface 1 at all three settings: the lens is focused by moving the second and the third group
  inside.
- The F-number is part of an image in the text. The introduction speaks of F/2.0 and F/2.8.
- The table was read by an AI from the text of the patent and traced before it was taken.
