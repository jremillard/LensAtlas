# Optical disc lens or collimator, 4 elements, 1 mm

- lens: US4332442A/embodiment-6
- source: US4332442A
- example: Embodiment 6, in text.md
- type: optical disc lens or collimator
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- numerical_aperture: 0.45
- half_field_deg: not given
- wavelength_um: 0.6328
- reading: program

## Description

An optical disc lens or collimator by Olympus Optical Co., Ltd. from the patent "Reproducing
objective for video disks". It has 4 elements with spherical surfaces only. The focal length is 1
mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index is at 0.6328 um. The Abbe number is that of the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 0.9. The patent prints the
  numerical aperture, 0.45, and no F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.7269 | 0.2312 | 1.49819 / 57.8 | element 1 |
| 2 | -2.3833 | 0.0925 | air |  |
| 3 | -1.0641 | 0.2081 | 1.49819 / 57.8 | element 2 |
| 4 | -1.6543 | 0.9249 | air |  |
| 5 | 1.5397 | 0.2081 | 1.49819 / 57.8 | element 3 |
| 6 | -3.1801 | 0.0116 | air |  |
| 7 | 0.7601 | 0.1387 | 1.72309 / 28.46 | element 4 |
| 8 | 1.8463 | 0.624326 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 6 in text.md |
| f_element1 | focal length of element 1 in air |  | 2.955 | mm | 0.0236 | printed | lens table of Embodiment 6 in text.md |
| f_element2 | focal length of element 2 in air |  | -6.782 | mm | 0.0543 | printed | lens table of Embodiment 6 in text.md |
| f_element3 | focal length of element 3 in air |  | 2.113 | mm | 0.0169 | printed | lens table of Embodiment 6 in text.md |
| f_element4 | focal length of element 4 in air |  | 1.696 | mm | 0.0136 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- The magnification of -1/18.5, the working distance WD = 0.578 and the cover glass, t = 0.15 thick
  with an index of 1.50. They agree with the table.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
