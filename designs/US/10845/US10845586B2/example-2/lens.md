# Endoscope objective, 9 elements, 0.97 mm, f/3.6, two focus positions

- lens: US10845586B2/example-2
- source: US10845586B2
- example: Example 2, in text.md
- type: endoscope objective
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 0.97
- f_number: 3.6
- half_field_deg: 80.915
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective from the patent "Endoscope optical system" by OLYMPUS CORPORATION. It has 9
lens elements, 3 pairs of them cemented, and sees 161.8 degrees at f/3.6. One group moves to go from
normal observation to magnified observation at a shorter distance; both positions are given. The
field is very wide, with strong barrel distortion.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | object distance | d11 | d15 | F-number | half field (deg) |
|---|---|---|---|---|---|
| 1 | 11.8 | 0.27 | 1.9 | 3.6 | 80.915 |
| 2 | 1.51 | 1.87 | 0.3 | 4.4 | 44.895 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3 | 1.88300/40.76 |  |
| 2 | 0.942 | 0.74 | air |  |
| 3 | infinity | 0.35 | 1.52100/65.12 | plane-parallel plate |
| 4 | infinity | 0.17 | air |  |
| 5 | -4.022 | 1.72 | 1.58144/40.75 |  |
| 6 | -1.766 | 0.26 | air |  |
| 7 | infinity | 0.7 | 1.53172/48.84 |  |
| 8 | -1.151 | 0.26 | 1.92286/18.90 |  |
| 9 | -1.825 | 0.04 | air |  |
| 10 | infinity | 0.03 | air | stop |
| 11 | infinity | d11 | air |  |
| 12 | infinity | 0.22 | 1.77250/49.60 |  |
| 13 | 1.352 | 0.48 | 1.69895/30.13 |  |
| 14 | 4.178 | 0.09 | air |  |
| 15 | infinity | d15 | air |  |
| 16 | 4.753 | 1.04 | 1.81600/46.62 |  |
| 17 | -4.04 | 0.04 | air |  |
| 18 | 3.956 | 1.44 | 1.48749/70.23 |  |
| 19 | -2.089 | 0.3 | 1.95906/17.47 |  |
| 20 | 15.196 | 1.73 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.97 | mm | 0.00388 | printed | data of Example 2 in text.md |
| f_2 | focal length | position 2 | 1.19 | mm | 0.00476 | printed | data of Example 2 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Object: the patent does not print its distance. The values are the distance that is in focus at
  the printed image plane, calculated.
- Focal length of position 1: the table gives 0.9765 mm and the patent prints 0.97. The patent
  rounds to two decimals, and cuts off here.
- Focal length of position 2: the table gives 1.198 mm and the patent prints 1.19. The patent rounds
  to two decimals, and cuts off here.
- Field: the image height is not printed. A chief ray at 80.915 degrees meets the image at 1.002 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
