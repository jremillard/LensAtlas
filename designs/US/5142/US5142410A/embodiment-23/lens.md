# Relay lens of an endoscope, 1:1, NA 0.1, two cemented rods

- lens: US5142410A/embodiment-23
- source: US5142410A
- example: Embodiment 23, in text.md
- type: relay lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -1
- numerical_aperture: 0.1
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

- Object at a distance of 5 from surface 1.
- Stop: 5 behind surface 4, the middle of the space.
- Numerical aperture at the object 0.1.
- Field: object heights up to 2.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.8488 | 2 | 1.71700 / 47.94 |  |
| 2 | -10.5911 | 36 | 1.62004 / 36.25 | asphere |
| 3 | 10.5911 | 2 | 1.71700 / 47.94 | asphere |
| 4 | -29.8488 | 10 | air |  |
| 5 | 29.8488 | 2 | 1.71700 / 47.94 |  |
| 6 | -10.5911 | 36 | 1.62004 / 36.25 | asphere |
| 7 | 10.5911 | 2 | 1.71700 / 47.94 | asphere |
| 8 | -29.8488 | 5 | air |  |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 2 | 0 | 2.3353E-04 |
| 3 | 0 | -2.3353E-04 |
| 6 | 0 | 2.3353E-04 |
| 7 | 0 | -2.3353E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | paraxial image distance from the last surface |  | 5 | mm | 0.02 | printed | text: the lens is symmetric, so the picture lies as far behind it as the object in front |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the image height. The magnification is -1, so the object has the same height.
- The patent prints 10^-3 for E2 but 10^-4 for E3, E6 and E7, although the lens is symmetric. With
  10^-3 for all four the rays on the axis agree to 0.01 waves, with 10^-4 they are 0.7 waves apart.
  So 10^-3 is used.
- Stop: the text puts the pupil plane P in the middle of the symmetric lens. With the stop there
  the chief rays leave the object parallel to the axis (calculated), as the printed entrance pupil
  at infinity asks.
- The table was read by an AI from the text of the patent and traced before it was taken.
