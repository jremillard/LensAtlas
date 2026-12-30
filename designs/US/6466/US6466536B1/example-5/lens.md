# Optical disc lens or collimator, 2 elements, 0.496 mm

- lens: US6466536B1/example-5
- source: US6466536B1
- example: Example 5, in text.md
- type: optical disc lens or collimator
- elements: 2
- surfaces: sphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 0.496
- numerical_aperture: 0.9
- half_field_deg: not given
- wavelength_um: 0.41
- reading: program

## Description

An optical disc lens or collimator by Fuji Photo Optical Co., Ltd. from the patent "Objective lens
for high-density optical recording medium". It has 2 elements with spherical surfaces only. The
focal length is 0.496 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.41 um.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 0.8934. The patent prints the
  numerical aperture, 0.9, and no F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.48792 | 0.58 | 1.52749 | element 1 |
| 2 | -2.61523 | 0.196 | air |  |
| 3 | 0.3 | 0.295 | 1.68981 | element 2 |
| 4 | infinity | 0.001284 | air | to the image |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.49636 | mm | 0.006 | printed | lens table of Example 5 in text.md |
| f_element1 | focal length of element 1 in air |  | 0.83333 | mm | 0.00667 | printed | lens table of Example 5 in text.md |
| f_element2 | focal length of element 2 in air |  | 0.4349 | mm | 0.006 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
