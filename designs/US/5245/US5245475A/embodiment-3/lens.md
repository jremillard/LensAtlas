# Endoscope objective, 7 elements, 10 to 18.914 mm, f/4.91

- lens: US5245475A/embodiment-3
- source: US5245475A
- example: Embodiment 3, in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 10 to 18.914
- f_number: 4.91
- half_field_deg: not given
- magnification: -0.0226 to -0.0452
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Imaging optical system for
endoscopes". It has 7 elements with spherical surfaces only. The focal length is 10 to 18.914 mm at
f/4.91. It is used at a magnification of -0.0226 to -0.0452. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 442.5562 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the last thickness is calculated, the paraxial image of the object.

| position | focal length | F-number | half field (deg) | d5 | d8 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 10 | 4.913 | not given | 2.118 | 3.53 | 0.847 | 6.24086 |
| 2 | 18.914 | 4.913 | not given | 3.232 | 0.487 | 2.776 | 6.24301 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4426 | 1.51633 / 64.15 |  |
| 2 | infinity | 1.3719 | air |  |
| 3 | 6.208 | 0.593 | 1.72 / 50.25 | element 1 |
| 4 | -6.208 | 0.354 | 1.80518 / 25.43 | element 2 |
| 5 | 276.9352 | d5 | air |  |
| 6 | -4.4263 | 0.6519 | 1.85026 / 32.28 | element 3 |
| 7 | -1.8721 | 0.354 | 1.6968 / 56.49 | element 4 |
| 8 | 4.4745 | d8 | air |  |
| 9 | 8.0397 | 1.2082 | 1.61765 / 55.05 | element 5 |
| 10 | -6.2215 | 0.0885 | air |  |
| 11 | 4.0919 | 2.1154 | 1.51633 / 64.15 | element 6 |
| 12 | -4.0919 | 0.354 | 1.85026 / 32.28 | element 7 |
| 13 | 8.8045 | d13 | air |  |
| 14 | infinity | 0.4426 | 1.51633 / 64.15 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 18.914 | mm | 0.0757 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The object distance is printed. The magnification and the last thickness are calculated from it.
