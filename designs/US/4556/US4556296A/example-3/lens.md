# Optical disc lens or collimator, 3 elements, 4.5 mm

- lens: US4556296A/example-3
- source: US4556296A
- example: Example 3, in text.md
- type: optical disc lens or collimator
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.5
- numerical_aperture: 0.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An optical disc lens or collimator by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Objective lens for use with
information storage disks". It has 3 elements with spherical surfaces only. The focal length is 4.5
mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 4.5. The patent prints the
  numerical aperture, 0.5, and no F-number.
- Field: not given in the lens table.
- Image plane: the back of the cover glass. The last thickness is what is left to the paraxial
  focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.502 | 1.5 | 1.78569 | element 1 |
| 2 | 1000 | 0.8 | air |  |
| 3 | -4.249 | 1.481 | 1.78569 | element 2 |
| 4 | -4.805 | 0.3 | air |  |
| 5 | 3.712 | 1.412 | 1.8689 | element 3 |
| 6 | 7.982 | 2 | air |  |
| 7 | infinity | 1.2 | 1.49 | cover glass of the disc |
| 8 | infinity | -0.003296 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.5 | mm | 0.051 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
