# Camera lens, 7 elements, 1 mm, f/2

- lens: US4165916A/table-4
- source: US4165916A
- example: Table 4 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2
- half_field_deg: 14.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Objective lens system with close
object focusing aberration correction". It has 7 elements with spherical surfaces only. The focal
length is 1 mm at f/2, with a half field of 14.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.708 | 0.085 | 1.7495 / 50.4 | element 1 |
| 2 | 3.767 | 0.007 | air |  |
| 3 | 0.443 | 0.144 | 1.7495 / 50.4 | element 2 |
| 4 | 0.899 | 0.03 | air |  |
| 5 | 1.985 | 0.04 | 1.733 / 28.1 | element 3 |
| 6 | 0.27 | 0.172 | air |  |
| 7 | -0.415 | 0.025 | 1.6645 / 35.7 | element 4 |
| 8 | 0.997 | 0.065 | 1.6779 / 55.5 | element 5 |
| 9 | -0.633 | 0.0015 | air |  |
| 10 | 2.313 | 0.075 | 1.7106 / 43.2 | element 6 |
| 11 | -0.541 | 0.07 | air |  |
| 12 | -0.296 | 0.03 | 1.7106 / 43.2 | element 7 |
| 13 | -0.315 | 0.51 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Table 4 in text.md |
| bf | paraxial focus from the last surface |  | 0.51 | mm | 0.008 | printed | Table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the space behind surface 6 is printed as 1.172 and taken as 0.172. Focal
  length and image distance then follow.
- The table was read by an AI from the text of the patent and traced before it was taken.
