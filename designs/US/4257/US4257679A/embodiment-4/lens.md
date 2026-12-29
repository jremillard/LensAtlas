# Optical disc lens or collimator, 4 elements, 1 mm

- lens: US4257679A/embodiment-4
- source: US4257679A
- example: Embodiment 4, in text.md
- type: optical disc lens or collimator
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.6328
- reading: program
- numerical_aperture: 0.45

## Description

An optical disc lens or collimator by Olympus Optical Co., Ltd. from the patent "Reproducing
objective for video disks". It has 4 elements with spherical surfaces only. The focal length is 1
mm, with a numerical aperture of 0.45.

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
| 1 | 1.4482 | 0.1779 | 1.77861 / 25.71 | element 1 |
| 2 | infinity | 0.0474 | air |  |
| 3 | -2.1026 | 0.1186 | 1.51462 / 64.15 | element 2 |
| 4 | infinity | 0.9834 | air |  |
| 5 | 2.0859 | 0.1779 | 1.77861 / 25.71 | element 3 |
| 6 | -5.2958 | 0.0119 | air |  |
| 7 | 0.5147 | 0.1542 | 1.77861 / 25.71 | element 4 |
| 8 | 0.7703 | 0.406367 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| f_element1 | focal length of element 1 in air |  | 1.8599 | mm | 0.0149 | printed | lens table of Embodiment 4 in text.md |
| f_element2 | focal length of element 2 in air |  | -4.0858 | mm | 0.0327 | printed | lens table of Embodiment 4 in text.md |
| f_element3 | focal length of element 3 in air |  | 1.9425 | mm | 0.0155 | printed | lens table of Embodiment 4 in text.md |
| f_element4 | focal length of element 4 in air |  | 1.5759 | mm | 0.0126 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- The magnification of -1/14, the working distance W.D. = 0.3913 and the cover glass, t = 0.1305
  thick with an index of 1.51. They agree with the table.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Aperture: the numerical aperture is printed for the side of the disk, with a magnification of
  -1/14.
