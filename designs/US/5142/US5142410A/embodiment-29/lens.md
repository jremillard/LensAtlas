# Relay lens of an endoscope, 1:1, NA 0.1009, two rods and a lens between them

- lens: US5142410A/embodiment-29
- source: US5142410A
- example: Embodiment 29, in text.md
- type: relay lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -1
- numerical_aperture: 0.1009
- wavelength_um: 0.5876
- reading: AI

## Description

A relay lens for a stiff endoscope, by Olympus. It hands the picture on through the narrow tube at
the same size. It has two equal glass rods and a single negative lens halfway between them. Some
surfaces are aspheric. From the patent "Image relaying optical system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The entrance pupil is at infinity, as printed: the chief rays leave the object parallel to the
  axis.

## System

- Object at a distance of 6.5574 from surface 1.
- Stop: 2.459 behind surface 3, the middle of the space.
- Numerical aperture at the object 0.1009.
- Field: object heights up to 1.5.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.1909 | 36 | 1.64000 / 60.09 |  |
| 2 | -6.207 | 4.9836 | air | asphere |
| 3 | -5 | 4.918 | 1.53172 / 48.90 | asphere |
| 4 | 5 | 4.9836 | air | asphere |
| 5 | 6.207 | 36 | 1.64000 / 60.09 | asphere |
| 6 | -26.1909 | 6.5574 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | 0 | 1.3594E-03 | -6.7302E-06 |
| 3 | 0 | 5.5702E-03 | -2.2417E-04 |
| 4 | 0 | -5.5702E-03 | 2.2417E-04 |
| 5 | 0 | -1.3594E-03 | 6.7302E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | paraxial image distance from the last surface |  | 6.5574 | mm | 0.02 | printed | text: the lens is symmetric, so the picture lies as far behind it as the object in front |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the image height. The magnification is -1, so the object has the same height.
- The patent prints F with a minus sign for both surface 2 and surface 5. The lens is symmetric, so
  the signs must be opposite. Minus at surface 2 gives the sharper picture on and off the axis.
- Stop: the text puts the pupil plane P in the middle of the symmetric lens. With the stop there
  the chief rays leave the object parallel to the axis (calculated), as the printed entrance pupil
  at infinity asks.
- The table was read by an AI from the text of the patent and traced before it was taken.
