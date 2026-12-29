# Optical disc lens or collimator, 4 elements, 1 mm

- lens: US4257679A/embodiment-2
- source: US4257679A
- example: Embodiment 2, in text.md
- type: optical disc lens or collimator
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5461
- reading: program

## Description

An optical disc lens or collimator by Olympus Optical Co., Ltd. from the patent "Reproducing
objective for video disks". It has 4 elements with spherical surfaces only. The focal length is 1
mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.5414 | 0.2378 | 1.77861 / 25.71 | element 1 |
| 2 | infinity | 0.0595 | air |  |
| 3 | -1.904 | 0.1189 | 1.51462 / 64.15 | element 2 |
| 4 | infinity | 0.9276 | air |  |
| 5 | 1.9428 | 0.1784 | 1.77861 / 25.71 | element 3 |
| 6 | -4.9656 | 0.0951 | air |  |
| 7 | 0.5191 | 0.1546 | 1.77861 / 25.71 | element 4 |
| 8 | 0.7852 | 0.407646 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| f_element1 | focal length of element 1 in air |  | 1.9795 | mm | 0.0158 | printed | lens table of Embodiment 2 in text.md |
| f_element2 | focal length of element 2 in air |  | -3.6998 | mm | 0.0296 | printed | lens table of Embodiment 2 in text.md |
| f_element3 | focal length of element 3 in air |  | 1.814 | mm | 0.0145 | printed | lens table of Embodiment 2 in text.md |
| f_element4 | focal length of element 4 in air |  | 1.5682 | mm | 0.0125 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
