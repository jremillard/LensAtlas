# Lens for a micromirror projector: projection lens for copying at 1/7.3

- lens: US6382799B1/projection-lens-2
- source: US6382799B1
- example: Table 4, in text.md
- type: projection lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -0.137646
- wavelength_um: 0.5876
- reading: AI

## Description

A micromirror panel (DMD) switches its mirrors on and off by tilting them. In this patent by Minolta
the light for the panel does not arrive parallel, which keeps the light of the switched-off mirrors
out of the projection lens. This is the lens that projects the picture. A prism and the cover glass
of the panel stand behind it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 502.7 from surface 1.
- Stop: surface 8.
- Numerical aperture at the object 0.0114705.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.179 | 3 | 1.49310/83.58 |  |
| 2 | 32.871 | 5 | air |  |
| 3 | 49.759 | 3 | 1.49310/83.58 |  |
| 4 | -225.536 | 1 | air |  |
| 5 | 16.338 | 4.4 | 1.61800/63.39 |  |
| 6 | 36.055 | 1.9 | 1.54072/47.20 |  |
| 7 | 14.631 | 7.7 | air |  |
| 8 | infinity | 14.7 | air | stop |
| 9 | -12.34 | 1.9 | 1.54072/47.20 |  |
| 10 | 104.809 | 2.4 | air |  |
| 11 | 258.924 | 4.4 | 1.49310/83.58 |  |
| 12 | -23.4 | 1 | air |  |
| 13 | -47.793 | 4 | 1.49310/83.58 |  |
| 14 | -22.46 | 0.5 | air |  |
| 15 | -172.048 | 3.5 | 1.49310/83.58 |  |
| 16 | -57.91 | 1.5 | air |  |
| 17 | 782.234 | 3.5 | 1.49310/83.58 |  |
| 18 | -96.762 | 23.87 | air |  |
| 19 | infinity | 32.5 | 1.51680/64.20 |  |
| 20 | infinity | 4 | air |  |
| 21 | infinity | 3 | 1.50847/61.19 |  |
| 22 | infinity | 0.4960945 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -0.137646 |  | 0.000551 | printed | Table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the effective F-number 6 on the side of the panel. With the magnification it
  gives the numerical aperture 0.01147 at the object.
- The table was read by an AI from the text of the patent and traced before it was taken.
