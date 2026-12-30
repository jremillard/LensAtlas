# Cemented doublet with a gradient along the axis, f = 200 mm, embodiment 2

- lens: US4810070A/embodiment-2
- source: US4810070A
- example: Embodiment 2
- type: collimator lens
- elements: 3
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 200.0
- f_number: 4.0
- wavelength_um: 0.5876
- reading: AI

## Description

A cemented doublet, for example for a collimator. The index and the dispersion of the front lens
change along the axis near its first surface. This corrects the spherical aberration for blue light
as well, which an ordinary doublet cannot do. From Canon.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index of the gradients with the columns term and value: n(r, z) = sum of N_ij r^i z^j. The term
  N20 is the coefficient of r², N01 the one of z. r is the distance from the axis, z is measured
  from the vertex of the surface where the glass begins, positive to the right.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 119.67951 | 5 | gradient 1 |  |
| 2 | infinity | 5 | 1.501142/58.05 | plane where the gradient ends |
| 3 | -107.06252 | 7 | 1.7285/28.50 |  |
| 4 | -247.77507 | 192.661 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | term | value |
|---|---|---|---|
| 1 | 0.5876 | N00 | 1.50636 |
| 1 | 0.5876 | N01 | -1.30977E-03 |
| 1 | 0.5876 | N02 | 5.32292E-05 |
| 1 | 0.4358 | N00 | 1.51514 |
| 1 | 0.4358 | N01 | -9.30485E-04 |
| 1 | 0.4358 | N02 | 5.57045E-05 |
| 1 | 0.6563 | N00 | 1.50413 |
| 1 | 0.6563 | N01 | -1.3846E-03 |
| 1 | 0.6563 | N02 | 5.272E-05 |
| 1 | 0.4861 | N00 | 1.51135 |
| 1 | 0.4861 | N01 | -1.1088E-03 |
| 1 | 0.4861 | N02 | 5.424E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 200 | mm | 0.8 | printed | table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first lens is graded only near its front. Behind that its index is constant. So the lens is
  divided here by a plane that does not bend the light, and surface numbers behind it are one higher
  than in the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
