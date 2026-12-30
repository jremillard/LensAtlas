# Telephoto lens, 11 elements, 100 mm

- lens: US4534626A/embodiment-2
- source: US4534626A
- example: Embodiment 2 in text.md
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
| 1 | 59.8879 | 8.6593 | 1.4565 / 90.8 | element 1 |
| 2 | -251.3768 | 0.2021 | air |  |
| 3 | 44.1635 | 6.8041 | 1.497 / 81.61 | element 2 |
| 4 | 233.0781 | 3.0103 | air |  |
| 5 | -862.4809 | 2.8866 | 1.65412 / 39.7 | element 3 |
| 6 | 34.9286 | 2.8866 | air |  |
| 7 | 42.233 | 5.6082 | 1.618 / 63.38 | element 4 |
| 8 | 1869.8698 | 13.454 | air |  |
| 9 | -78.7197 | 3.5052 | 1.734 / 51.49 | element 5 |
| 10 | -41.0364 | 2.0619 | 1.4645 / 65.94 | element 6 |
| 11 | 57.4054 | 5.287 | air |  |
| 12 | -396.6589 | 3.299 | 1.74077 / 27.79 | element 7 |
| 13 | -45.4103 | 1.6495 | 1.50847 / 60.83 | element 8 |
| 14 | 26.7992 | 17.882 | air |  |
| 15 | 49.1045 | 3.0923 | 1.7725 / 49.66 | element 9 |
| 16 | -46.2095 | 1.2371 | air |  |
| 17 | -43.3235 | 1.2371 | 1.64769 / 33.8 | element 10 |
| 18 | 28.8379 | 2.7629 | 1.6779 / 55.33 | element 11 |
| 19 | -317.9854 | 1.6495 | air |  |
| 20 | infinity | 1.0309 | 1.51633 / 64.15 |  |
| 21 | infinity | 30.99634 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 2 in text.md |
| f_b | focal length of the second group |  | -91.7 | mm | 0.367 | printed | Embodiment 2 in text.md |
| f_c | focal length of the third group |  | -63.7 | mm | 0.255 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The spaces are those for a distant object. The patent also prints them for objects at 3.05 m and
  1.03 m, but not for which real focal length, so these settings are left out.
- All lengths are for a focal length of 100.
- The table was read by an AI from the text of the patent and traced before it was taken.
