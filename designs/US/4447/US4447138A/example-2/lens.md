# Optical disc lens or collimator, 4 elements, 4.5 mm

- lens: US4447138A/example-2
- source: US4447138A
- example: Example 2, in text.md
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
| 1 | 11.188 | 0.92 | 1.74411 | element 1 |
| 2 | 206.715 | 0.1 | air |  |
| 3 | 7.056 | 1.03 | 1.74411 | element 2 |
| 4 | 20.253 | 0.48 | air |  |
| 5 | -6.667 | 3.46 | 1.4826 | element 3 |
| 6 | -6.515 | 0.1 | air |  |
| 7 | 4.161 | 0.91 | 1.8689 | element 4 |
| 8 | 16 | 1.4 | air |  |
| 9 | infinity | 1.2 | 1.49 | cover glass of the disc |
| 10 | infinity | 0.004683 | air | to the image |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.5 | mm | 0.051 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
