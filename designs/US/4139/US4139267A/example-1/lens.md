# Optical disc lens or collimator, 3 elements, 10 mm

- lens: US4139267A/example-1
- source: US4139267A
- example: Example 1, in text.md
- type: optical disc lens or collimator
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- numerical_aperture: 0.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An optical disc lens or collimator by Canon Kabushiki Kaisha from the patent "Lens having high resolving power". It has 3
elements with spherical surfaces only. The focal length is 10 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 15 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 10. The patent prints the
  numerical aperture, 0.5, and no F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.33297 | 3.54922 | 1.80024 | element 1 |
| 2 | -106.00698 | 1.13716 | air |  |
| 3 | -12.05644 | 1.1264 | 1.51385 | element 2 |
| 4 | -18.59293 | 5.08022 | air |  |
| 5 | 8.01846 | 4.6728 | 1.80024 | element 3 |
| 6 | 124.02474 | 4.098598 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 4.0986 | mm | 0.0164 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
