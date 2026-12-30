# Reproduction lens, 3 elements, 1 mm

- lens: US4741606A/embodiment-2
- source: US4741606A
- example: Embodiment 2, in text.md
- type: reproduction lens
- elements: 3
- surfaces: sphere
- materials: constant index
- configurations: 1
- object: finite
- focal_length_mm: 1
- numerical_aperture: 0.55
- half_field_deg: not given
- magnification: -0.37
- wavelength_um: 0.87
- reading: program

## Description

A reproduction lens by Minolta Camera Kabushiki Kaisha from the patent "Objective lens system for
optical recording and reading device". It has 3 elements with spherical surfaces only. The focal
length is 1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.87 um.

## System

- Object at a distance of 2.57568 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 1.1. The patent prints the
  numerical aperture, 0.55, and no F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.341 | 1.78866 | element 1 |
| 2 | -1.584 | 0.716 | air |  |
| 3 | infinity | 0.341 | 1.73009 | element 2 |
| 4 | -1.689 | 0.114 | air |  |
| 5 | 1.291 | 0.341 | 1.78866 | element 3 |
| 6 | 13.37 | 0.638167 | air | to the image |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Object distance: calculated from the printed magnification, -0.37, like the distance of the image.
