# Relay lens of an endoscope, 1:1, NA 0.1024, two rods and a lens between them

- lens: US5142410A/embodiment-34
- source: US5142410A
- example: Embodiment 34, in text.md
- type: relay lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -1
- numerical_aperture: 0.1024
- wavelength_um: 0.5876
- reading: AI

## Description

A relay lens for a stiff endoscope, by Olympus. It hands the picture on through the narrow tube at
the same size. It has two equal glass rods and a group of lenses halfway between them. Some surfaces
are aspheric. From the patent "Image relaying optical system".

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
- Stop: 0.81965 behind surface 4, the middle of the space.
- Numerical aperture at the object 0.1024.
- Field: object heights up to 1.5.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.7948 | 32.7869 | 1.64000 / 60.09 |  |
| 2 | -7.8114 | 8.1967 | air | asphere |
| 3 | -11.4754 | 1.6393 | 1.69895 / 30.12 | asphere |
| 4 | 16.3934 | 1.6393 | 1.51633 / 64.15 |  |
| 5 | -16.3934 | 1.6393 | 1.69895 / 30.12 |  |
| 6 | 11.4754 | 8.1967 | air | asphere |
| 7 | 7.8114 | 32.7869 | 1.64000 / 60.09 | asphere |
| 8 | -42.7948 | 6.5574 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | 0 | 5.6374E-04 | -1.3021E-06 |
| 3 | 0 | 1.5567E-03 | -5.893E-05 |
| 6 | 0 | -1.5567E-03 | 5.893E-05 |
| 7 | 0 | -5.6374E-04 | 1.3021E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | paraxial image distance from the last surface |  | 6.5574 | mm | 0.02 | printed | text: the lens is symmetric, so the picture lies as far behind it as the object in front |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the image height. The magnification is -1, so the object has the same height.
- The patent prints F with a minus sign for both surface 2 and surface 7. The lens is symmetric, so
  the signs must be opposite. Minus at surface 2 gives the sharper picture on and off the axis.
- Stop: the text puts the pupil plane P in the middle of the symmetric lens. With the stop there
  the chief rays leave the object parallel to the axis (calculated), as the printed entrance pupil
  at infinity asks.
- The table was read by an AI from the text of the patent and traced before it was taken.
