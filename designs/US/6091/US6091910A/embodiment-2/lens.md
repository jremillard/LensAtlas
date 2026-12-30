# Viewfinder eyepiece of a digital reflex camera with Porro prism, 2 elements, 22.6 mm

- lens: US6091910A/embodiment-2
- source: US6091910A
- example: Embodiment 2 in text.md
- type: eyepiece
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 22.61
- wavelength_um: 0.5876
- reading: AI

## Description

The eyepiece of a digital reflex camera by Olympus from the patent "Finder for single-lens reflex
type digital cameras": the second half of a Porro prism with a curved exit face and two lenses with
one aspheric surface each. The focal length is 22.61 mm (calculated).

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1.0017 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use a pupil of 4 mm at the eye
  for drawings.
- Field: object heights up to 5.
- Image plane: none, the light leaves for the eye. The last thickness is the distance of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 4.4 | 1.5254 / 56.25 | prism |
| 2 | infinity | 11.9 | 1.5254 / 56.25 | prism, behind the first reflection |
| 3 | infinity | 13.3 | 1.5254 / 56.25 | prism, behind the second reflection |
| 4 | infinity | 8.4 | 1.5254 / 56.25 | prism, behind the third reflection |
| 5 | -27.198 | 0.3 | air |  |
| 6 | 14.907 | 6.1 | 1.49241 / 57.66 | element 1 |
| 7 | -27.438 | 2.3 | air | asphere |
| 8 | -48.009 | 1.3 | 1.58423 / 30.49 | element 2, asphere |
| 9 | 23.754 | 15.5 | air | to the eye |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | 0 | 1.0531E-04 | -7.7711E-07 | 4.5344E-09 |
| 8 | 0 | 5.1686E-05 | -7.8733E-07 | 4.1723E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| focal_length_ratio | radius of the exit face of the prism (surface 5) divided by the focal length of the whole |  | -1.203 |  | 0.005 | printed | RP/fE in text.md, second embodiment |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The reflections in the prism are drawn straight: the thicknesses have the sizes of the table
  without the change of sign.
- The light runs from the picture on the screen, 10 mm across (image height 5), to the eye. It
  leaves with -1.00 dioptre (calculated).
- Misprint corrected: the thickness d7 of the first lens is 6.1, the patent text has 1.8283, a
  number copied from the first embodiment (its d7). With 6.1 the focal length is 22.605 mm and the
  four printed ratios follow (L/(np fE) = 1.102, RP/fE = -1.203, -0.353), and the light leaves with
  -1.000 dioptre as in the first embodiment. With 1.8283 the focal length is 24.0 mm, the ratio
  -1.133 and the light leaves with -1.69 dioptres.
- The table was read by an AI from the text of the patent and traced before it was taken.
