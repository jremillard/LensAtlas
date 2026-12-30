# Viewfinder eyepiece of a digital reflex camera with prism, 2 elements, 22 mm

- lens: US6091910A/embodiment-1
- source: US6091910A
- example: Embodiment 1 in text.md
- type: eyepiece
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 22
- wavelength_um: 0.5876
- reading: AI

## Description

The eyepiece of a digital reflex camera by Olympus from the patent "Finder for single-lens reflex
type digital cameras": a roof prism with a curved exit face and two lenses with one aspheric surface
each. The focal length is 22.00 mm (calculated).

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1.2963 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use a pupil of 4 mm at the eye
  for drawings.
- Field: object heights up to 5.
- Image plane: none, the light leaves for the eye. The last thickness is the distance of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 12.07 | 1.60311 / 60.68 | prism |
| 2 | infinity | 12.5 | 1.60311 / 60.68 | prism, behind the first reflection |
| 3 | infinity | 15 | 1.60311 / 60.68 | prism, behind the second reflection |
| 4 | -288.0113 | 0.5 | air |  |
| 5 | 7.6141 | 4 | 1.60311 / 60.68 | element 1 |
| 6 | 16.548 | 1.8283 | air | asphere |
| 7 | 10.5578 | 1.2 | 1.80518 / 25.43 | element 2, asphere |
| 8 | 8.4362 | 15.4907 | air | to the eye |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 6 | 0 | 2.4415E-05 | 1.5628E-06 |
| 7 | 0 | -3.2789E-04 | -5.8462E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| focal_length_ratio | radius of the exit face of the prism (surface 4) divided by the focal length of the whole |  | -13.093 |  | 0.05 | printed | RP/fE in text.md, first embodiment |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The reflections in the prism are drawn straight: the thicknesses have the sizes of the table
  without the change of sign.
- The light runs from the picture on the screen, 10 mm across (image height 5), to the eye. It
  leaves with -1.00 dioptre (calculated).
- The table was read by an AI from the text of the patent and traced before it was taken.
