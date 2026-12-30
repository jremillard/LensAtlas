# Camera lens, 8 elements, 0.998 mm, f/1.9

- lens: US4018512A/embodiment-2
- source: US4018512A
- example: Embodiment 2 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.998
- f_number: 1.9
- half_field_deg: 31.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Retrofocus type lens". It has 8
elements with spherical surfaces only. The focal length is 0.998 mm at f/1.9, with a half field of
31.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.24093 | 0.05 | 1.5163 / 64 | element 1 |
| 2 | 0.55341 | 0.509 | air |  |
| 3 | 0.95487 | 0.193 | 1.7883 / 47.4 | element 2 |
| 4 | -1.8969 | 0.18 | air |  |
| 5 | -0.60451 | 0.1 | 1.7234 / 38 | element 3 |
| 6 | -0.37761 | 0.028 | 1.6129 / 37 | element 4 |
| 7 | 1.08344 | 0.06 | air |  |
| 8 | -2.65747 | 0.028 | 1.699 / 30.1 | element 5 |
| 9 | 1.26887 | 0.124 | 1.6968 / 55.6 | element 6 |
| 10 | -0.8562 | 0.01 | air |  |
| 11 | -3.54327 | 0.08 | 1.6204 / 60.3 | element 7 |
| 12 | -0.96141 | 0.01 | air |  |
| 13 | 187.79343 | 0.06 | 1.6204 / 60.3 | element 8 |
| 14 | -2.11797 | 1.072 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.998 | mm | 0.00399 | printed | Embodiment 2 in text.md |
| bf | paraxial focus from the last surface |  | 1.072 | mm | 0.005988 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the radius of surface 12 has lost its minus sign. Focal length and image
  distance then follow.
- The table was read by an AI from the text of the patent and traced before it was taken.
