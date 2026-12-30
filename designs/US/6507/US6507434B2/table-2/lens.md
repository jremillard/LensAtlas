# Lens of a fly-eye array for microscope lighting, 16 mm

- lens: US6507434B2/table-2
- source: US6507434B2
- example: Table 2, in text.md
- type: microscope condenser
- elements: 1
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.0
- wavelength_um: 0.5876
- reading: AI

## Description

One small lens of a fly-eye array by Nikon. Many of them side by side split the light of the lamp
into small beams that overlap in the microscope, so the picture is lit evenly. The front surface
throws an image of the lamp onto the rear surface.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.27 | 24.2 | 1.51680 / 64.1 |  |
| 2 | -8.27 | 0.04753898 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16 | mm | 0.04 | printed | Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The whole array has many of these lenses. Only one is described.
- The table was read by an AI from the text of the patent and traced before it was taken.
- **Doubtful value** `f` (calculated 15.9548): 16 mm is a rounded number.
