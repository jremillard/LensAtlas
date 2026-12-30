# Telephoto lens, 11 elements, 100 mm

- lens: US4534626A/embodiment-4
- source: US4534626A
- example: Embodiment 4 in text.md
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
| 1 | 53.6493 | 9.8969 | 1.497 / 81.61 | element 1 |
| 2 | -233.4347 | 0.2021 | air |  |
| 3 | 50.309 | 5.9794 | 1.617 / 62.79 | element 2 |
| 4 | 192.5768 | 3.0103 | air |  |
| 5 | -408.8411 | 2.8866 | 1.65412 / 39.7 | element 3 |
| 6 | 33.941 | 2.8866 | air |  |
| 7 | 41.2077 | 5.6082 | 1.497 / 81.61 | element 4 |
| 8 | 747.8051 | 14.211 | air |  |
| 9 | -79.7637 | 3.5052 | 1.734 / 51.49 | element 5 |
| 10 | -49.0299 | 2.0619 | 1.4645 / 65.94 | element 6 |
| 11 | 69.9918 | 4.31 | air |  |
| 12 | 626.3769 | 3.299 | 1.68893 / 31.08 | element 7 |
| 13 | -40.7052 | 1.6495 | 1.51742 / 52.41 | element 8 |
| 14 | 30.5153 | 18.122 | air |  |
| 15 | 63.0751 | 3.0928 | 1.7725 / 49.66 | element 9 |
| 16 | -44.3549 | 1.2371 | air |  |
| 17 | -41.3072 | 1.2371 | 1.62004 / 36.25 | element 10 |
| 18 | 29.8059 | 2.7629 | 1.6779 / 55.33 | element 11 |
| 19 | -231.6445 | 1.6495 | air |  |
| 20 | infinity | 1.0309 | 1.51633 / 64.15 |  |
| 21 | infinity | 30.99655 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 4 in text.md |
| f_b | focal length of the second group |  | -96.2 | mm | 0.385 | printed | Embodiment 4 in text.md |
| f_c | focal length of the third group |  | -86.8 | mm | 0.347 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The spaces are those for a distant object. The patent also prints them for objects at 3.05 m and
  1.03 m, but not for which real focal length, so these settings are left out.
- All lengths are for a focal length of 100.
- The table was read by an AI from the text of the patent and traced before it was taken.
