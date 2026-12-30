# Relay viewfinder with a diffractive surface, 4 acrylic lenses

- lens: US6049435A/embodiment-1
- source: US6049435A
- example: Embodiment 1 in text.md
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
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ in mm at the design
  wavelength of 0.5876 um, first order. At another wavelength λ the path is φ λ / 0.5876 (λ in um).
  A negative C2 focuses.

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
| 1 | 7.426 | 5 | 1.49176 / 57.4 | element 1, asphere |
| 2 | -8.188 | 33.59 | air |  |
| 3 | infinity | 1 | 1.49176 / 57.4 | plate or prism, drawn straight |
| 4 | infinity | 0.5 | air | diffractive |
| 5 | 13.822 | 3 | 1.49176 / 57.4 | element 2, asphere |
| 6 | -13.996 | 37.11 | air |  |
| 7 | 18.205 | 4 | 1.49176 / 57.4 | element 3, asphere |
| 8 | -10.686 | 15 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | -9.86E-04 | -5.48E-06 |
| 5 | 0 | -1.53E-04 | -4.47E-06 |
| 7 | 0 | -2.73E-04 | 6.51E-07 |

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 4 | -0.002884508 | 3.196326e-05 | -2.544135e-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| relay | focal length of surfaces 3 to 6 |  | 13.63 | mm | 0.055 | printed | Table 5, Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnification 0.554; the light reaches the eye with -0.85
  diopters.
- The patent prints the optical path difference of the grooves in wavelengths, with the terms P2, P4
  and so on. They were multiplied by the d line, 0.00058756 mm. The printed focal length of the
  grooves, 173.34 mm, and the printed path of -52.9 wavelengths at the height 3.309 mm follow.
- The patent prints no magnification.
- The table was read by an AI from the text of the patent and traced before it was taken.
