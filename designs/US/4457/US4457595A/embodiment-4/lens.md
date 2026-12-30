# Telephoto lens, 11 elements, 98.4309 to 100 mm

- lens: US4457595A/embodiment-4
- source: US4457595A
- example: Embodiment 4 in text.md
- type: telephoto lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 98.4309 to 100
- half_field_deg: 5.1
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by Olympus Optical Co., Ltd. from the patent "Large relative aperture telephoto
lens system". It has 11 elements with spherical surfaces only. The focal length is 98.4309 to 100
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
| 1 | 100 | inf | 5.1 | 14.2136 | 3.3715 | 17.8557 | 33.66863 |
| 2 | 99.9831 | 3050 | not given | 15.7089 | 4.1971 | 14.7113 | 34.49544 |
| 3 | 98.4309 | 1030 | not given | 20.3641 | 4.1971 | 9.2309 | 35.32784 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 67.6668 | 7.835 | 1.60311 / 60.7 | element 1 |
| 2 | -249.6781 | 0.2019 | air |  |
| 3 | 46.155 | 6.3918 | 1.497 / 81.61 | element 2 |
| 4 | 201.1326 | 3.0928 | air |  |
| 5 | -397.5636 | 3.0928 | 1.64769 / 33.8 | element 3 |
| 6 | 42.9978 | 2.8864 | air |  |
| 7 | 66.2145 | 4.9485 | 1.497 / 81.61 | element 4 |
| 8 | 3864.6596 | d8 | air |  |
| 9 | -109.1493 | 3.5876 | 1.70154 / 41.21 | element 5 |
| 10 | -46.535 | 2.8866 | 1.49831 / 65.03 | element 6 |
| 11 | 111.3747 | d11 | air |  |
| 12 | 437.191 | 3.5052 | 1.58144 / 40.75 | element 7 |
| 13 | -56.9916 | 2.4742 | 1.49831 / 65.03 | element 8 |
| 14 | 30.3915 | d14 | air |  |
| 15 | 98.7285 | 3.0928 | 1.7725 / 49.66 | element 9 |
| 16 | -36.9204 | 1.2368 | air |  |
| 17 | -34.1713 | 1.2371 | 1.60342 / 38.01 | element 10 |
| 18 | 27.4803 | 3.0928 | 1.734 / 51.49 | element 11 |
| 19 | -239.0432 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 99.9831 | mm | 0.4 | printed | Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 98.4309 | mm | 0.394 | printed | Embodiment 4 in text.md |
| fg5 | focal length of component 5, surfaces 9 to 11 |  | -152.6 | mm | 0.15 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is counted from surface 1. With it the image lies at the same distance from
  surface 1 at all three settings: the lens is focused by moving the second and the third group
  inside.
- The F-number is part of an image in the text. The introduction speaks of F/2.0 and F/2.8.
- One space is printed with a comma, "3,3715".
- The table was read by an AI from the text of the patent and traced before it was taken.
