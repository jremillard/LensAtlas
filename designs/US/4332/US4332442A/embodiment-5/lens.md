# Optical disc lens or collimator, 4 elements, 1 mm

- lens: US4332442A/embodiment-5
- source: US4332442A
- example: Embodiment 5, in text.md
- type: optical disc lens or collimator
- elements: 4
- surfaces: sphere
- materials: constant index
- configurations: 1
- object: finite
- focal_length_mm: 1
- numerical_aperture: 0.45
- half_field_deg: not given
- magnification: -0.05405
- wavelength_um: 0.6328
- reading: program

## Description

An optical disc lens or collimator by Olympus Optical Co., Ltd. from the patent "Reproducing
objective for video disks". It has 4 elements with spherical surfaces only. The focal length is 1
mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.6328 um (the Abbe numbers are at the d line).

## System

- Object at a distance of 17.9304 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 0.9. The patent prints the
  numerical aperture, 0.45, and no F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.3727 | 0.2298 | 1.49819 / 57.8 | element 1 |
| 2 | -2.5701 | 0.0919 | air |  |
| 3 | -1.1415 | 0.3218 | 1.49819 / 57.8 | element 2 |
| 4 | -1.7673 | 0.8963 | air |  |
| 5 | 1.1733 | 0.2298 | 1.49819 / 57.8 | element 3 |
| 6 | -3.7409 | 0.0115 | air |  |
| 7 | 0.5716 | 0.1379 | 1.49819 / 57.8 | element 4 |
| 8 | 1.4758 | 0.559361 | air | to the image |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 5 in text.md |
| f_element1 | focal length of element 1 in air |  | 2.515 | mm | 0.0201 | printed | lens table of Embodiment 5 in text.md |
| f_element2 | focal length of element 2 in air |  | -7.805 | mm | 0.0624 | printed | lens table of Embodiment 5 in text.md |
| f_element3 | focal length of element 3 in air |  | 1.821 | mm | 0.0146 | printed | lens table of Embodiment 5 in text.md |
| f_element4 | focal length of element 4 in air |  | 1.782 | mm | 0.0143 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object distance: calculated from the printed magnification, -0.05405, like the distance of the
  image.
- Misprint corrected: the thickness of surface 2 is printed as 0.919 and taken as 0.0919. As
  printed, the focal length does not follow from the table. A program tried every single wrong
  digit, lost sign and shifted decimal point. This is the change that gives the printed focal length
  and the sharpest picture.
