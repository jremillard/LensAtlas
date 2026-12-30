# Lens for a micromirror projector: wide projection lens, magnification 1/75

- lens: US6382799B1/projection-lens-1
- source: US6382799B1
- example: Table 1, in text.md
- type: projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -0.013298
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
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 940 from surface 1.
- Stop: surface 9.
- Numerical aperture at the object 0.00166225.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 128.643 | 3.4 | 1.49700/81.61 |  |
| 2 | 19.866 | 6.9 | air |  |
| 3 | 31.541 | 4.3 | 1.49300/58.34 |  |
| 4 | 18.345 | 34 | air | asphere |
| 5 | 22.373 | 2.4 | 1.61800/63.39 |  |
| 6 | 12.227 | 2.1 | air |  |
| 7 | 16.628 | 2.4 | 1.67339/29.25 |  |
| 8 | -399.082 | 0 | air |  |
| 9 | infinity | 9.45 | air | stop |
| 10 | -50.979 | 2.5 | 1.75520/27.53 |  |
| 11 | 20.485 | 6.2 | 1.61800/63.39 |  |
| 12 | -22.02 | 1.6 | air |  |
| 13 | -9048.956 | 1.8 | 1.68150/36.64 |  |
| 14 | 24.696 | 3.8 | air |  |
| 15 | -196.973 | 4.3 | 1.49700/81.61 |  |
| 16 | -27.221 | 0.3 | air |  |
| 17 | 34.349 | 7.2 | 1.49700/81.61 |  |
| 18 | -37.552 | 7 | air |  |
| 19 | infinity | 24 | 1.51680/64.20 |  |
| 20 | infinity | 3 | air |  |
| 21 | infinity | 2.75 | 1.50847/61.19 |  |
| 22 | infinity | 1.224765 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | -1 | -1.4732E-05 | -2.5711E-08 | -3.1031E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -0.013298 |  | 5.32e-05 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the effective F-number 4 on the side of the panel. With the magnification it
  gives the numerical aperture 0.001662 at the object.
- The formula of the text puts the term A8 on H^6. It is taken as H^8.
- ε of the patent is K + 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
