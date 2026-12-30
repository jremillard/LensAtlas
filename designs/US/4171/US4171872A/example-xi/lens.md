# Teleconverter in front of a camera lens, 1.42 times

- lens: US4171872A/example-xi
- source: US4171872A
- example: Example XI, in text.md
- type: converter lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- f_number: 8
- wavelength_um: 0.5876
- reading: AI

## Description

Five lenses in front of the lens of an instant camera make its focal length one and a half times as
long. An older design in a patent of Polaroid.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.01355 behind surface 14, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.4542 | 0.0775 | 1.589 / 61.3 | SK-5 |
| 2 | 11.68 | 0.0042 | air |  |
| 3 | 0.7129 | 0.0999 | 1.589 / 61.3 | SK-5 |
| 4 | -0.7133 | 0.0184 | 1.736 / 32.0 | BaSF-53 |
| 5 | 1.348 | 0.0283 | air |  |
| 6 | -7.76 | 0.0344 | 1.650 / 39.2 | BaSF-10 |
| 7 | -0.3176 | 0.0089 | 1.589 / 61.3 | SK-5 |
| 8 | 0.2765 | 0.0732 | air |  |
| 9 | 0.219 | 0.0189 | 1.678 / 55.2 | LaK-N12 |
| 10 | infinity | 0.0074 | air |  |
| 11 | -0.5792 | 0.0079 | 1.511 / 60.4 | K-7 |
| 12 | 0.3279 | 0.0105 | air |  |
| 13 | -0.5321 | 0.0079 | 1.626 / 35.7 | F-1 |
| 14 | 0.3397 | 0.0271 | air |  |
| 15 | 1.126 | 0.0168 | 1.651 / 55.9 | LaK-22 |
| 16 | -0.2673 | 0.995 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| height_ratio | height of the axis ray at the last surface divided by its height at surface 1 |  | 0.704 |  | 0.005 | printed | Table II (Hn) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints all lengths as parts of the focal length of the objective, which is 1. The unit
  is called mm here.
- Surfaces 1 to 8 are the attachment, surfaces 9 to 16 the objective of the camera with four lenses.
  It is focused by moving its first lens, so the spaces after surfaces 8, 10 and 16 are for use with
  the attachment.
- The patent prints 1.0014 for the last space. The paraxial focus lies at 0.9950 for an object at
  infinity; the patent focuses for all colors and a wide aperture.
- This is a bought attachment, a Yashinon 1.4x, printed here for comparison.
- Stop: the text says that the aperture stop of the objective is between its last two lenses,
  without a distance. The middle of the space is taken.
- Aperture: F/8 is printed as the largest aperture of the objective. The attachment in front
  changes the focal length but not the F-number.
- The table was read by an AI from the text of the patent and traced before it was taken.
