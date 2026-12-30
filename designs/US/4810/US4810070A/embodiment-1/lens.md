# Cemented doublet with a gradient along the axis, f = 200 mm, embodiment 1

- lens: US4810070A/embodiment-1
- source: US4810070A
- example: Embodiment 1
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
| 1 | 120.34837 | 3.27896 | gradient 1 |  |
| 2 | infinity | 5 | 1.501142/58.05 | plane where the gradient ends |
| 3 | -102.23244 | 7 | 1.7285/28.50 |  |
| 4 | -236.48223 | 193.8004 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | term | value |
|---|---|---|---|
| 1 | 0.5876 | N00 | 1.5039 |
| 1 | 0.5876 | N01 | -8.38297E-04 |
| 1 | 0.4358 | N00 | 1.5132 |
| 1 | 0.4358 | N01 | -4.02526E-04 |
| 1 | 0.6563 | N00 | 1.50156 |
| 1 | 0.6563 | N01 | -9.24378E-04 |
| 1 | 0.4861 | N00 | 1.50916 |
| 1 | 0.4861 | N01 | -6.0934E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 200 | mm | 0.8 | printed | table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first lens is graded only near its front. Behind that its index is constant. So the lens is
  divided here by a plane that does not bend the light, and surface numbers behind it are one higher
  than in the patent.
- The table prints N0 at the F line as 1.50196. The Abbe number 66.30 that the text gives for this
  place and the d and C lines ask for 1.50916, so two digits are swapped. It is corrected here.
- The table was read by an AI from the text of the patent and traced before it was taken.
