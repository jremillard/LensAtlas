# Optical disc lens or collimator, 2 elements, 1 mm

- lens: US4525040A/embodiment-2
- source: US4525040A
- example: Embodiment 2, in text.md
- type: optical disc lens or collimator
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- numerical_aperture: 0.47
- half_field_deg: not given
- wavelength_um: 0.8
- reading: program

## Description

An optical disc lens or collimator by Olympus Optical Co., Ltd. from the patent "Lens system for
optical recording type disks". It has 2 elements and one aspheric surface. The focal length is 1 mm,
with a numerical aperture of 0.47.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index is at 0.8 um. The Abbe number is that of the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 0.94. The patent prints the
  numerical aperture, 0.47, and no F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.2284 | 0.3913 | 1.48421 / 57.45 | element 1, asphere |
| 2 | -128.3837 | 0.0217 | air |  |
| 3 | 0.6522 | 0.3696 | 1.48421 / 57.45 | element 2 |
| 4 | 5.3566 | 0.624388 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | -9.309E-02 | -1.0297E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| f_element1 | focal length of element 1 in air |  | 2.515 | mm | 0.0201 | printed | lens table of Embodiment 2 in text.md |
| f_element2 | focal length of element 2 in air |  | 1.495 | mm | 0.012 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- The working distance d4 = 0.4494 and the cover glass d5 = 0.2609, index 1.48821. They agree with
  the table.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
