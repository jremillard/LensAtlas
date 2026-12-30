# Relay lens of an endoscope, 1:1, NA 0.11, two cemented rods

- lens: US5142410A/embodiment-14
- source: US5142410A
- example: Embodiment 14, in text.md
- type: relay lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -1
- numerical_aperture: 0.11
- wavelength_um: 0.5876
- reading: AI

## Description

A relay lens for a stiff endoscope, by Olympus. It hands the picture on through the narrow tube at
the same size. It has two equal glass rods, back to back, each with a lens cemented to both ends.
Some surfaces are aspheric. From the patent "Image relaying optical system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The entrance pupil is at infinity, as printed: the chief rays leave the object parallel to the
  axis.

## System

- Object at a distance of 12 from surface 1.
- Stop: 12 behind surface 4, the middle of the space.
- Numerical aperture at the object 0.11.
- Field: object heights up to 2.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.8327 | 2 | 1.69680 / 55.52 | asphere |
| 2 | -17.3056 | 22 | 1.63980 / 34.48 |  |
| 3 | 17.3056 | 2 | 1.69680 / 55.52 |  |
| 4 | -26.8327 | 24 | air | asphere |
| 5 | 26.8327 | 2 | 1.69680 / 55.52 | asphere |
| 6 | -17.3056 | 22 | 1.63980 / 34.48 |  |
| 7 | 17.3056 | 2 | 1.69680 / 55.52 |  |
| 8 | -26.8327 | 12 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 1 | 0 | -1.9835E-05 |
| 4 | 0 | 1.9835E-05 |
| 5 | 0 | -1.9835E-05 |
| 8 | 0 | 1.9835E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | paraxial image distance from the last surface |  | 12 | mm | 0.02 | printed | text: the lens is symmetric, so the picture lies as far behind it as the object in front |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the image height. The magnification is -1, so the object has the same height.
- Stop: the text puts the pupil plane P in the middle of the symmetric lens. With the stop there
  the chief rays leave the object parallel to the axis (calculated), as the printed entrance pupil
  at infinity asks.
- The table was read by an AI from the text of the patent and traced before it was taken.
