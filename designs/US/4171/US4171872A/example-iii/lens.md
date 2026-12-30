# Teleconverter in front of a camera lens, 1.50 times

- lens: US4171872A/example-iii
- source: US4171872A
- example: Example III, in text.md
- type: converter lens
- elements: 8
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: infinity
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
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.01355 behind surface 12, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.2969 | 0.1181 | 1.740 / 28.2 | SF-3 |
| 2 | 0.1619 | 0.0816 | 1.501 / 56.4 | K-10 |
| 3 | -1.732 | 0.0305 | air |  |
| 4 | -2.888 | 0.018 | 1.678 / 55.2 | LaK-N12 |
| 5 | 0.1755 | 0.0856 | 1.492 / 57.4 | Plexi |
| 6 | 0.5777 | 0.0732 | air | asphere |
| 7 | 0.219 | 0.0189 | 1.678 / 55.2 | LaK-N12 |
| 8 | infinity | 0.0063 | air |  |
| 9 | -0.5792 | 0.0079 | 1.511 / 60.4 | K-7 |
| 10 | 0.3279 | 0.0105 | air |  |
| 11 | -0.5321 | 0.0079 | 1.626 / 35.7 | F-1 |
| 12 | 0.3397 | 0.0271 | air |  |
| 13 | 1.126 | 0.0168 | 1.651 / 55.9 | LaK-22 |
| 14 | -0.2673 | 0.9898 | air |  |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 6 | -4.874 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| height_ratio | height of the axis ray at the last surface divided by its height at surface 1 |  | 0.665 |  | 0.005 | printed | Table II (Hn) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints all lengths as parts of the focal length of the objective, which is 1. The unit
  is called mm here.
- Surfaces 1 to 6 are the attachment, surfaces 7 to 14 the objective of the camera with four lenses.
  It is focused by moving its first lens, so the spaces after surfaces 6, 8 and 14 are for use with
  the attachment.
- The patent prints 1.0004 for the last space. The paraxial focus lies at 0.9898 for an object at
  infinity; the patent focuses for all colors and a wide aperture.
- Surface 6 is a conic. The patent prints beta = -4.874 for it, in a formula that is only in a
  drawing. It is read as K here; no expected value depends on it.
- Stop: the text says that the aperture stop of the objective is between its last two lenses,
  without a distance. The middle of the space is taken.
- Aperture: F/8 is printed as the largest aperture of the objective. The attachment in front
  changes the focal length but not the F-number.
- The table was read by an AI from the text of the patent and traced before it was taken.
