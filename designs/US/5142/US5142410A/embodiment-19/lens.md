# Relay lens of an endoscope, 1:1, NA 0.09, two cemented rods

- lens: US5142410A/embodiment-19
- source: US5142410A
- example: Embodiment 19, in text.md
- type: relay lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -1
- numerical_aperture: 0.09
- wavelength_um: 0.5876
- reading: AI

## Description

A relay lens for a stiff endoscope, by Olympus. It hands the picture on through the narrow tube at
the same size. It has two equal glass rods, back to back, each with a lens cemented to both ends.
All surfaces are spherical. From the patent "Image relaying optical system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The entrance pupil is at infinity, as printed: the chief rays leave the object parallel to the
  axis.

## System

- Object at a distance of 5 from surface 1.
- Stop: 5 behind surface 4, the middle of the space.
- Numerical aperture at the object 0.09.
- Field: object heights up to 2.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.2015 | 1 | 1.67003 / 47.25 |  |
| 2 | 5.2091 | 38 | 1.51633 / 64.15 |  |
| 3 | -7.9404 | 1 | 1.66998 / 39.27 |  |
| 4 | -13.476 | 10 | air |  |
| 5 | 13.476 | 1 | 1.66998 / 39.27 |  |
| 6 | 7.9404 | 38 | 1.51633 / 64.15 |  |
| 7 | -5.2091 | 1 | 1.67003 / 47.25 |  |
| 8 | -11.2015 | 5 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | paraxial image distance from the last surface |  | 5 | mm | 0.02 | printed | text: the lens is symmetric, so the picture lies as far behind it as the object in front |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the image height. The magnification is -1, so the object has the same height.
- Stop: the text puts the pupil plane P in the middle of the symmetric lens. With the stop there
  the chief rays leave the object parallel to the axis (calculated), as the printed entrance pupil
  at infinity asks.
- The table was read by an AI from the text of the patent and traced before it was taken.
