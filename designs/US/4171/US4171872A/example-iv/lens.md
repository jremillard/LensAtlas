# Teleconverter in front of a camera lens, 1.51 times

- lens: US4171872A/example-iv
- source: US4171872A
- example: Example IV, in text.md
- type: converter lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- f_number: 8
- wavelength_um: 0.5876
- reading: AI

## Description

Four lenses in front of the lens of an instant camera make its focal length one and a half times as
long. By Polaroid.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 8.5 from surface 1.
- Stop: 0.01355 behind surface 11, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.2515 | 0.1102 | 1.713 / 53.8 | LaK-8 |
| 2 | 0.1496 | 0.0814 | 1.465 / 65.8 | FK-3 |
| 3 | 0.5623 | 0.018 | 1.713 / 53.8 | LaK-8 |
| 4 | 0.1752 | 0.0725 | 1.465 / 65.8 | FK-3 |
| 5 | 0.4302 | 0.021 | air |  |
| 6 | 0.219 | 0.0189 | 1.678 / 55.2 | LaK-N12 |
| 7 | infinity | 0.0241 | air |  |
| 8 | -0.5792 | 0.0079 | 1.511 / 60.4 | K-7 |
| 9 | 0.3279 | 0.0105 | air |  |
| 10 | -0.5321 | 0.0079 | 1.626 / 35.7 | F-1 |
| 11 | 0.3397 | 0.0271 | air |  |
| 12 | 1.126 | 0.0168 | 1.651 / 55.9 | LaK-22 |
| 13 | -0.2673 | 0.9952 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| height_ratio | height of the axis ray at the last surface divided by its height at surface 1 | object at 8.5 | 0.66 |  | 0.005 | printed | Table II (Hn) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints all lengths as parts of the focal length of the objective, which is 1. The unit
  is called mm here.
- Surfaces 1 to 5 are the attachment, surfaces 6 to 13 the objective of the camera with four lenses.
  It is focused by moving its first lens, so the spaces after surfaces 5, 7 and 13 are for use with
  the attachment.
- The patent prints 1.0014 for the last space. The paraxial focus lies at 0.9952 for an object at
  8.5; the patent focuses for all colors and a wide aperture.
- This example is focused for a portrait at 8.5 focal lengths. The printed height belongs to that
  distance.
- Stop: the text says that the aperture stop of the objective is between its last two lenses,
  without a distance. The middle of the space is taken.
- Aperture: F/8 is printed as the largest aperture of the objective. The attachment in front
  changes the focal length but not the F-number.
- The table was read by an AI from the text of the patent and traced before it was taken.
