# Camera lens, 8 elements, 1 mm, f/1.9

- lens: US4018512A/embodiment-1
- source: US4018512A
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.9
- half_field_deg: 31.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Retrofocus type lens". It has 8
elements with spherical surfaces only. The focal length is 1 mm at f/1.9, with a half field of 31.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.19931 | 0.05 | 1.51633 / 64 | element 1 |
| 2 | 0.53902 | 0.502 | air |  |
| 3 | 0.94324 | 0.193 | 1.77252 / 49.6 | element 2 |
| 4 | -1.80218 | 0.18 | air |  |
| 5 | -0.62505 | 0.1 | 1.72 / 43.7 | element 3 |
| 6 | -0.37736 | 0.03 | 1.62606 / 39.1 | element 4 |
| 7 | 1.10829 | 0.06 | air |  |
| 8 | -2.42094 | 0.03 | 1.69895 / 30.1 | element 5 |
| 9 | 1.28205 | 0.12 | 1.6968 / 55.6 | element 6 |
| 10 | -0.83459 | 0.01 | air |  |
| 11 | -3.53215 | 0.08 | 1.6968 / 55.6 | element 7 |
| 12 | -1.01977 | 0.01 | air |  |
| 13 | -18.1301 | 0.08 | 1.6968 / 55.6 | element 8 |
| 14 | -2.17492 | 1.071853 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
