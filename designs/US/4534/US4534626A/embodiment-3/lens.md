# Telephoto lens, 11 elements, 100 mm

- lens: US4534626A/embodiment-3
- source: US4534626A
- example: Embodiment 3 in text.md
- type: telephoto lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- half_field_deg: 5.1
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by Olympus Optical Co., Ltd. from the patent "Large relative aperture telephoto
lens system". It has 11 elements with spherical surfaces only. The focal length is 100 mm, with a
half field of 5.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: 5.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.7405 | 8.6598 | 1.4565 / 90.8 | element 1 |
| 2 | -259.0883 | 0.2021 | air |  |
| 3 | 46.3425 | 6.8041 | 1.618 / 63.38 | element 2 |
| 4 | 218.5592 | 3.0103 | air |  |
| 5 | -2292.0957 | 2.8866 | 1.65412 / 39.7 | element 3 |
| 6 | 33.3375 | 2.8866 | air |  |
| 7 | 41.5626 | 5.6082 | 1.497 / 81.61 | element 4 |
| 8 | 345.6092 | 14.205 | air |  |
| 9 | -80.4007 | 3.5052 | 1.734 / 51.49 | element 5 |
| 10 | -48.8973 | 2.0619 | 1.4645 / 65.94 | element 6 |
| 11 | 73.0621 | 4.076 | air |  |
| 12 | 387.0852 | 3.299 | 1.68893 / 31.08 | element 7 |
| 13 | -41.6552 | 1.6495 | 1.51742 / 52.41 | element 8 |
| 14 | 29.362 | 18.3 | air |  |
| 15 | 59.3546 | 3.0928 | 1.734 / 51.49 | element 9 |
| 16 | -43.3501 | 1.2371 | air |  |
| 17 | -41.1688 | 1.2371 | 1.61293 / 37 | element 10 |
| 18 | 29.1501 | 2.7629 | 1.6779 / 55.33 | element 11 |
| 19 | -250.4883 | 1.6495 | air |  |
| 20 | infinity | 1.0309 | 1.51633 / 64.15 |  |
| 21 | infinity | 30.99618 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 3 in text.md |
| f_b | focal length of the second group |  | -99.8 | mm | 0.399 | printed | Embodiment 3 in text.md |
| f_c | focal length of the third group |  | -86.5 | mm | 0.346 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The spaces are those for a distant object. The patent also prints them for objects at 3.05 m and
  1.03 m, but not for which real focal length, so these settings are left out.
- All lengths are for a focal length of 100.
- The table was read by an AI from the text of the patent and traced before it was taken.
