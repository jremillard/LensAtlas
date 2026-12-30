# Optical disc lens or collimator, 4 elements, 4.5 mm

- lens: US4447138A/example-1
- source: US4447138A
- example: Example 1, in text.md
- type: optical disc lens or collimator
- elements: 4
- surfaces: sphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 4.5
- numerical_aperture: 0.5
- half_field_deg: not given
- wavelength_um: 0.78
- reading: program

## Description

An optical disc lens or collimator by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Objective
system for video disc". It has 4 elements with spherical surfaces only. The focal length is 4.5 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.78 um.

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
| 1 | 10.06 | 1.3 | 1.74411 | element 1 |
| 2 | 110.131 | 0.1 | air |  |
| 3 | 6.331 | 1.7 | 1.74411 | element 2 |
| 4 | 16.52 | 0.51 | air |  |
| 5 | -4.726 | 2 | 1.74411 | element 3 |
| 6 | -5.197 | 0.1 | air |  |
| 7 | 4.352 | 1.1 | 1.74411 | element 4 |
| 8 | 24.402 | 1.4 | air |  |
| 9 | infinity | 1.2 | 1.49 | cover glass of the disc |
| 10 | infinity | -0.001825 | air | to the image |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.5 | mm | 0.051 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
