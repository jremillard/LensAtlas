# Lens for a micromirror projector: condenser that images the end of a light rod on the panel, magnification 6

- lens: US6382799B1/illumination-lens-2
- source: US6382799B1
- example: Table 5, in text.md
- type: projector condenser
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -6.0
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

## System

- Object at a distance of 16 from surface 1.
- Stop: surface 5.
- Numerical aperture at the object 0.5.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -64.315 | 4.5 | 1.77250/49.77 |  |
| 2 | -22.913 | 9.9 | air |  |
| 3 | -182.799 | 4.5 | 1.77250/49.77 |  |
| 4 | -43.896 | 18.8 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | 155.336 | 3.1 | 1.80518/25.43 |  |
| 7 | 29.603 | 10 | 1.62041/60.29 |  |
| 8 | -63.674 | 260 | air |  |
| 9 | 95.098 | 6.5 | 1.77250/49.77 |  |
| 10 | infinity | 10 | air |  |
| 11 | infinity | 22.273 | 1.51680/64.20 |  |
| 12 | infinity | 24.602 | 1.51680/64.20 |  |
| 13 | infinity | 15.958 | air |  |
| 14 | infinity | 3.08 | 1.50847/61.19 |  |
| 15 | infinity | 2.602065 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -6 |  | 0.024 | printed | Table 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the effective F-number 6 on the side of the panel. With the magnification it
  gives the numerical aperture 0.5 at the object.
- The table was read by an AI from the text of the patent and traced before it was taken.
