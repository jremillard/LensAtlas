# Relay lens of an endoscope, 1:1, NA 0.1043, two rods and a lens between them

- lens: US5142410A/embodiment-36
- source: US5142410A
- example: Embodiment 36, in text.md
- type: relay lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -1
- numerical_aperture: 0.1043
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

- Object at a distance of 6.66 from surface 1.
- Stop: surface 4.
- Numerical aperture at the object 0.1043.
- Field: object heights up to 1.5.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.3953 | 36.67 | 1.69680 / 55.52 |  |
| 2 | -6.5914 | 4.17 | air | asphere |
| 3 | -6.1802 | 2.5 | 1.62041 / 60.27 | asphere |
| 4 | -3.3 | 2.5 | 1.63980 / 34.48 |  |
| 5 | 6.3755 | 4.17 | air | asphere |
| 6 | 6.5914 | 36.67 | 1.69680 / 55.52 | asphere |
| 7 | -24.3953 | 6.66 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | 0 | 1.3571E-03 | -1.4768E-05 |
| 3 | 0 | 4.2995E-03 | -1.8236E-04 |
| 5 | 0 | -3.9558E-03 | 1.8236E-04 |
| 6 | 0 | -1.3571E-03 | 1.4768E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | paraxial image distance from the last surface |  | 6.66 | mm | 0.02 | printed | text: the lens is symmetric, so the picture lies as far behind it as the object in front |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the image height. The magnification is -1, so the object has the same height.
- Stop: the text puts the pupil plane P in the middle of the symmetric lens. With the stop there
  the chief rays leave the object parallel to the axis (calculated), as the printed entrance pupil
  at infinity asks.
- The table was read by an AI from the text of the patent and traced before it was taken.
