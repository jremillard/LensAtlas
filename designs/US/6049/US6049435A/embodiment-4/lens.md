# Relay viewfinder with a diffractive surface, 4 acrylic lenses

- lens: US6049435A/embodiment-4
- source: US6049435A
- example: Embodiment 4 in text.md
- type: viewfinder
- elements: 4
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
| 1 | 31.641 | 2.5 | 1.49176 / 57.4 | element 1, asphere |
| 2 | -21.682 | 6.19 | air |  |
| 3 | 11.976 | 5 | 1.49176 / 57.4 | element 2, asphere |
| 4 | -11.73 | 35.35 | air |  |
| 5 | 12.245 | 2.8 | 1.49176 / 57.4 | element 3, asphere, diffractive |
| 6 | -14.321 | 35.21 | air |  |
| 7 | 15.187 | 4.5 | 1.49176 / 57.4 | element 4, asphere |
| 8 | -13.245 | 15 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | -1.62E-04 | 0 |
| 3 | 0 | -2.61E-04 | -1.323E-06 |
| 5 | 0 | -3.1E-04 | 0 |
| 7 | 0 | -2.29E-04 | 4.93E-07 |

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 5 | -0.002312225 | -2.266101e-05 | -1.829427e-07 | 6.944959e-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| relay | focal length of surfaces 5 to 6 |  | 13.12 | mm | 0.052 | printed | Table 5, Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnification 0.555; the light reaches the eye with -0.86
  diopters.
- The patent prints the optical path difference of the grooves in wavelengths, with the terms P2, P4
  and so on. They were multiplied by the d line, 0.00058756 mm. The printed focal length of the
  grooves, 216.24 mm, and the printed path of -38.8 wavelengths at the height 3.001 mm follow.
- The patent prints no magnification.
- The table was read by an AI from the text of the patent and traced before it was taken.
