# Optical disc lens or collimator, 3 elements, 1 mm

- lens: US4572623A/embodiment-2
- source: US4572623A
- example: Embodiment 2, in text.md
- type: optical disc lens or collimator
- elements: 3
- surfaces: sphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 1
- numerical_aperture: 0.47
- half_field_deg: not given
- wavelength_um: 0.78
- reading: program

## Description

An optical disc lens or collimator by Nippon Kogaku K.K. from the patent "Objective lens for optical
disc". It has 3 elements with spherical surfaces only. The focal length is 1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.78 um (the Abbe numbers are at the d line).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 0.94. The patent prints the
  numerical aperture, 0.47, and no F-number.
- Field: not given in the lens table.
- Image plane: the rear face of the cover glass, the last surface.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.1275 | 0.3218 | 1.61337 / 60.29 | element 1 |
| 2 | -1.2314 | 0.1379 | 1.83794 / 23 | element 2 |
| 3 | -3.8621 | 0.023 | air |  |
| 4 | 0.7194 | 0.2529 | 1.88646 / 35.76 | element 3 |
| 5 | 1.4061 | 0.5527 | air |  |
| 6 | infinity | 0.2759 | 1.55 | cover glass of the disc |
| 7 | infinity | 0 | air | disc surface, the image |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial image from the last surface of the table |  | 0 | mm | 0.004 | printed | lens table |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the distance s to the disc and its thickness t. The disc is polycarbonate; its
  index is not printed. 1.55 (usual at 780 nm) puts the image on the rear face.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
