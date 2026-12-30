# Relay viewfinder with a diffractive surface, 3 acrylic lenses

- lens: US6049435A/embodiment-2
- source: US6049435A
- example: Embodiment 2 in text.md
- type: viewfinder
- elements: 3
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Asahi Kogaku Kogyo Kabushiki Kaisha without prisms: the objective images the scene,
a relay lens images this picture once more and turns it upright, and an eyepiece shows it to the
eye. All parts are of one plastic (acrylic). Fine diffractive grooves in the relay correct the
colors.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ + C8 r⁸ in mm at the
  design wavelength of 0.5876 um, first order. At another wavelength λ the path is φ λ / 0.5876 (λ
  in um). A negative C2 focuses.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 mm for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves the finder for the eye. The eye relief is not printed; the
  last thickness of 15 mm is only for drawings.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.616 | 5 | 1.49176 / 57.4 | element 1, asphere |
| 2 | -8 | 42.59 | air |  |
| 3 | 19.097 | 3 | 1.49176 / 57.4 | element 2, asphere, diffractive |
| 4 | -17.179 | 45.16 | air |  |
| 5 | 16.57 | 4 | 1.49176 / 57.4 | element 3, asphere |
| 6 | -11.614 | 15 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | -1.045E-03 | -2.76E-06 |
| 3 | 0 | -6.5E-05 | -2.09E-06 |
| 5 | 0 | -2.46E-04 | 5.3E-07 |

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 3 | -0.002255878 | 1.960276e-05 | -9.89451e-07 | 1.378592e-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| relay | focal length of surfaces 3 to 4 |  | 17.5 | mm | 0.07 | printed | Table 5, Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnification 0.556; the light reaches the eye with -0.84
  diopters.
- The patent prints the optical path difference of the grooves in wavelengths, with the terms P2, P4
  and so on. They were multiplied by the d line, 0.00058756 mm. The printed focal length of the
  grooves, 221.64 mm, and the printed path of -45.1 wavelengths at the height 3.501 mm follow.
- The patent prints no magnification.
- The table was read by an AI from the text of the patent and traced before it was taken.
