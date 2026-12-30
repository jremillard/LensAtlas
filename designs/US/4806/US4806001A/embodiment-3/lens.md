# Endoscope objective, 6 elements, 1 mm, f/3.016

- lens: US4806001A/embodiment-3
- source: US4806001A
- example: Embodiment 3 in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.016
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective for an endoscope". It
has 6 elements with spherical surfaces only. The focal length is 1 mm at f/3.016, with a half field
of 60 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 60 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.3227 | 0.3327 | 1.883 / 40.78 | element 1 |
| 2 | 0.7651 | 0.4657 | air |  |
| 3 | infinity | 0.3327 | 1.53172 / 48.9 |  |
| 4 | infinity | 0.5089 | air |  |
| 5 | 2.3472 | 0.3279 | 1.741 / 52.68 | element 2 |
| 6 | -8.0069 | 0.2324 | air |  |
| 7 | 8.0069 | 0.3279 | 1.741 / 52.68 | element 3 |
| 8 | -2.3472 | 0.0665 | air |  |
| 9 | infinity | 0.0665 | air | stop |
| 10 | 4.0786 | 0.5611 | 1.51633 / 64.15 | element 4 |
| 11 | -0.7418 | 0.3327 | 1.80518 / 25.43 | element 5 |
| 12 | -1.2948 | 0.4657 | air |  |
| 13 | -0.9542 | 0.3327 | 1.72825 / 28.46 | element 6 |
| 14 | -1.8356 | 0.6653 | air |  |
| 15 | infinity | 0.3327 | 1.51633 / 64.15 |  |
| 16 | infinity | -0.07589325 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints IH = 1.0599 for the height of the image at 60 degrees. The calculated height is
  1.0131 for an object at infinity and 1.0598 for one 10 mm away. An endoscope works close to the
  object, but the text prints no distance, so the height is not compared.
- The table was read by an AI from the text of the patent and traced before it was taken.
