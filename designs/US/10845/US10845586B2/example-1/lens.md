# Endoscope objective, 9 elements, 1.02 mm, f/3.57, two focus positions

- lens: US10845586B2/example-1
- source: US10845586B2
- example: Example 1, in text.md
- type: endoscope objective
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1.02
- f_number: 3.57
- half_field_deg: 79.285
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective from the patent "Endoscope optical system" by OLYMPUS CORPORATION. It has 9
lens elements, 3 pairs of them cemented, and sees 158.6 degrees at f/3.57. One group moves to go
from normal observation to magnified observation at a shorter distance; both positions are given.
The field is very wide, with strong barrel distortion.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | object distance | d8 | d11 | F-number | half field (deg) |
|---|---|---|---|---|---|
| 1 | 19.3 | 0.45 | 0.97 | 3.57 | 79.285 |
| 2 | 6.55 | 1.24 | 0.18 | 3.53 | 75.645 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.53 | 1.88300/40.76 |  |
| 2 | 1.8 | 1.65 | air |  |
| 3 | infinity | 0.61 | 1.52100/65.12 | plane-parallel plate |
| 4 | infinity | 1.15 | air |  |
| 5 | -8.042 | 0.45 | 1.88300/40.76 |  |
| 6 | 2.669 | 2.27 | 1.84666/23.78 |  |
| 7 | infinity | 0.05 | air |  |
| 8 | infinity | d8 | air |  |
| 9 | 2.185 | 0.8 | 1.48749/70.23 |  |
| 10 | 2.272 | 0.83 | air |  |
| 11 | infinity | d11 | air |  |
| 12 | infinity | 0.08 | air | stop |
| 13 | 4.335 | 1.18 | 1.67270/32.10 |  |
| 14 | -1.766 | 0.45 | 2.00330/28.27 |  |
| 15 | -8.149 | 0.05 | air |  |
| 16 | -72.358 | 0.83 | 1.69895/30.13 |  |
| 17 | -3.415 | 0.05 | air |  |
| 18 | 8.082 | 1.01 | 1.48749/70.23 |  |
| 19 | -3.427 | 0.45 | 1.95906/17.47 |  |
| 20 | -11.59 | 4.96 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.02 | mm | 0.00408 | printed | data of Example 1 in text.md |
| f_2 | focal length | position 2 | 1.03 | mm | 0.00412 | printed | data of Example 1 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Object: the patent does not print its distance. The values are the distance that is in focus at
  the printed image plane, calculated.
- Focal length of position 1: the table gives 1.026 mm and the patent prints 1.02. The patent rounds
  to two decimals, and cuts off here.
- Field: the image height is not printed. A chief ray at 79.285 degrees meets the image at 0.9987
  mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
