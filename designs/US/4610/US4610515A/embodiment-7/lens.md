# Optical disc lens or collimator, 4 elements, 1 mm

- lens: US4610515A/embodiment-7
- source: US4610515A
- example: Embodiment 7, in text.md
- type: optical disc lens or collimator
- elements: 4
- surfaces: sphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 1
- numerical_aperture: 0.55
- half_field_deg: not given
- wavelength_um: 0.83
- reading: program

## Description

An optical disc lens or collimator by Nippon Kogaku K.K. from the patent "Objective lens for an
optical disc". It has 4 elements with spherical surfaces only. The focal length is 1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.83 um.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 1.1. The patent prints the
  numerical aperture, 0.55, and no F-number.
- Field: not given in the lens table.
- Image plane: the back of the cover glass. The last thickness is what is left to the paraxial
  focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.3486 | 0.2011 | 1.57074 | element 1 |
| 2 | 32.4115 | 0.3753 | 1.78151 | element 2 |
| 3 | -2.0382 | 0.7507 | air |  |
| 4 | 1.7826 | 0.3217 | 1.78151 | element 3 |
| 5 | 21.0971 | 0.0268 | air |  |
| 6 | 0.7768 | 0.4558 | 1.78151 | element 4 |
| 7 | 0.9873 | 0.421 | air |  |
| 8 | infinity | 0.3217 | 1.5 | cover glass of the disc |
| 9 | infinity | 2.8e-05 | air | to the image |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
