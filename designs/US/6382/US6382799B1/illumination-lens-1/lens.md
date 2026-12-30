# Lens for a micromirror projector: condenser that images the end of a light rod on the panel, magnification 3.9

- lens: US6382799B1/illumination-lens-1
- source: US6382799B1
- example: Table 2, in text.md
- type: projector condenser
- elements: 7
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: finite
- magnification: -3.92155
- wavelength_um: 0.5876
- reading: AI

## Description

A micromirror panel (DMD) switches its mirrors on and off by tilting them. In this patent by Minolta
the light for the panel does not arrive parallel, which keeps the light of the switched-off mirrors
out of the projection lens. This is the lens that lights the panel. It makes an enlarged picture of
the end of a glass rod on it. The prisms behind the lens are entered as flat plates.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 7.7 from surface 1.
- Stop: surface 6.
- Numerical aperture at the object 0.490194.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -548.92 | 5.5 | 1.62041/60.34 |  |
| 2 | -11.206 | 8.8 | air | asphere |
| 3 | 188.672 | 1.5 | 1.75520/27.53 |  |
| 4 | 14.311 | 10 | 1.62041/60.34 |  |
| 5 | -18.584 | 0 | air |  |
| 6 | infinity | 75.6 | air | stop |
| 7 | 40.1 | 5.5 | 1.62041/60.29 |  |
| 8 | infinity | 0 | air |  |
| 9 | infinity | 18.731 | 1.51680/64.20 |  |
| 10 | infinity | 19.572 | 1.51680/64.20 |  |
| 11 | infinity | 3.192 | air |  |
| 12 | infinity | 2.823 | 1.51680/64.20 |  |
| 13 | infinity | 0.6335892 | air |  |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 2 | -0.5 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -3.92155 |  | 0.0157 | printed | Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the effective F-number 4 on the side of the panel. With the magnification it
  gives the numerical aperture 0.4902 at the object.
- ε of the patent is K + 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
