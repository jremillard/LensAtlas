# Endoscope objective, 7 elements, 10 to 19.055 mm, f/4.91

- lens: US5245475A/embodiment-1
- source: US5245475A
- example: Embodiment 1, in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 10 to 19.055
- f_number: 4.91
- half_field_deg: not given
- magnification: -0.0226 to -0.0452
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Imaging optical system for
endoscopes". It has 7 elements with spherical surfaces only. The focal length is 10 to 19.055 mm at
f/4.91. It is used at a magnification of -0.0226 to -0.0452. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 443.5377 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the last thickness is calculated, the paraxial image of the object.

| position | focal length | F-number | half field (deg) | d5 | d8 | d15 |
|---|---|---|---|---|---|---|
| 1 | 10 | 4.913 | not given | 1.356 | 2.979 | 6.032843 |
| 2 | 19.055 | 4.913 | not given | 3.847 | 0.488 | 6.033433 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4435 | 1.51633 / 64.15 |  |
| 2 | infinity | 1.3306 | air |  |
| 3 | 6.6339 | 0.5766 | 1.72 / 50.25 | element 1 |
| 4 | -6.6339 | 0.4435 | 1.80518 / 25.43 | element 2 |
| 5 | infinity | d5 | air |  |
| 6 | -3.7801 | 0.6533 | 1.85026 / 32.28 | element 3 |
| 7 | -1.7534 | 0.3548 | 1.6968 / 56.49 | element 4 |
| 8 | 5.0275 | d8 | air |  |
| 9 | 12.6349 | 1.1495 | 1.61765 / 55.05 | element 5 |
| 10 | -5.3982 | 0.0887 | air |  |
| 11 | 4.4471 | 2.2177 | 1.51633 / 64.15 | element 6 |
| 12 | -4.4471 | 0.3548 | 1.85026 / 32.28 | element 7 |
| 13 | 14.4769 | 3.024 | air |  |
| 14 | infinity | 0.4435 | 1.51633 / 64.15 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 19.055 | mm | 0.0762 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The object distance is printed. The magnification and the last thickness are calculated from it.
