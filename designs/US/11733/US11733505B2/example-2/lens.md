# Endoscope objective, 9 elements, 1 mm, f/3.57, two focus positions

- lens: US11733505B2/example-2
- source: US11733505B2
- example: Example 2, in text.md
- type: endoscope objective
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 1.0
- f_number: 3.57
- half_field_deg: 80.58
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective from the patent "Endoscope" by OLYMPUS CORPORATION. It has 9 lens elements, 3
pairs of them cemented, and sees 161.2 degrees at f/3.57. One group moves to go from normal
observation to close observation at a shorter distance; both positions are given. The field is very
wide, with strong barrel distortion.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | d7 | d9 | d18 | F-number | half field (deg) |
|---|---|---|---|---|---|
| 1 | 0.48 | 1.76 | 4.8 | 3.57 | 80.58 |
| 2 | 1.26 | 0.99 | 4.72 | 3.53 | 75.765 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.52 | 1.88300/40.76 |  |
| 2 | 1.79 | 1.74 | air |  |
| 3 | infinity | 0.59 | 1.52100/65.12 | plane-parallel plate |
| 4 | infinity | 1.12 | air |  |
| 5 | -7.773 | 0.44 | 1.88300/40.76 |  |
| 6 | 2.611 | 2.22 | 1.84666/23.78 |  |
| 7 | infinity | d7 | air |  |
| 8 | 2.141 | 0.74 | 1.48749/70.23 |  |
| 9 | 2.227 | d9 | air |  |
| 10 | infinity | 0.07 | air | stop |
| 11 | 4.313 | 1.16 | 1.67270/32.10 |  |
| 12 | -1.731 | 0.44 | 2.00330/28.27 |  |
| 13 | -7.595 | 0.04 | air |  |
| 14 | -55.368 | 0.82 | 1.69895/30.13 |  |
| 15 | -3.35 | 0.04 | air |  |
| 16 | 7.811 | 0.99 | 1.48749/70.23 |  |
| 17 | -3.406 | 0.44 | 1.95906/17.47 |  |
| 18 | -12.287 | d18 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | data of Example 2 in text.md |
| f_2 | focal length | position 2 | 1 | mm | 0.004 | printed | data of Example 2 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Object: the patent does not print its distance. The printed distance fb is the paraxial image
  distance for an object at infinity, so infinity is used. The image sensor does not move, so in use
  the object of position 2 is near.
- Focal length of position 1: the table gives 1.01 mm and the patent prints 1. The patent rounds to
  two decimals, and the lens is scaled to a focal length of 1.
- Focal length of position 2: the table gives 1.008 mm and the patent prints 1. The patent rounds to
  two decimals, and the lens is scaled to a focal length of 1.
- Field: the image height is not printed. A chief ray at 80.58 degrees meets the image at 0.9757 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
