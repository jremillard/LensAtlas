# Telephoto lens, 11 elements, 100 mm

- lens: US4534626A/embodiment-1
- source: US4534626A
- example: Embodiment 1 in text.md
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
| 1 | 53.489 | 8.6598 | 1.497 / 81.61 | element 1 |
| 2 | -253.977 | 0.2021 | air |  |
| 3 | 47.1587 | 6.8041 | 1.497 / 81.61 | element 2 |
| 4 | 372.5134 | 3.0103 | air |  |
| 5 | -310.905 | 2.8866 | 1.65412 / 39.7 | element 3 |
| 6 | 34.3938 | 2.8866 | air |  |
| 7 | 42.6486 | 5.6082 | 1.618 / 63.38 | element 4 |
| 8 | 318.7505 | 12.622 | air |  |
| 9 | -85.4181 | 3.5052 | 1.734 / 51.49 | element 5 |
| 10 | -45.4995 | 2.0619 | 1.4645 / 65.94 | element 6 |
| 11 | 62.766 | 4.991 | air |  |
| 12 | -1545.6106 | 3.299 | 1.68893 / 31.08 | element 7 |
| 13 | -43.401 | 1.6495 | 1.50847 / 60.83 | element 8 |
| 14 | 28.0698 | 17.684 | air |  |
| 15 | 53.8086 | 3.0928 | 1.734 / 51.49 | element 9 |
| 16 | -44.0473 | 1.2371 | air |  |
| 17 | -41.2192 | 1.2371 | 1.62004 / 36.25 | element 10 |
| 18 | 28.2067 | 2.7629 | 1.6779 / 55.33 | element 11 |
| 19 | -223.1966 | 1.6495 | air |  |
| 20 | infinity | 1.0309 | 1.51633 / 64.15 |  |
| 21 | infinity | 30.996 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 1 in text.md |
| f_b | focal length of the second group |  | -98.8 | mm | 0.395 | printed | Embodiment 1 in text.md |
| f_c | focal length of the third group |  | -69.7 | mm | 0.279 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The spaces are those for a distant object. The patent also prints them for objects at 3.05 m and
  1.03 m, but not for which real focal length, so these settings are left out.
- All lengths are for a focal length of 100.
- The table was read by an AI from the text of the patent and traced before it was taken.
