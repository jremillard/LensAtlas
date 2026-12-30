# Viewfinder with a real picture, 2 elements, magnification 0.34

- lens: US6236813B1/example-4
- source: US6236813B1
- example: Example 4, in text.md
- type: viewfinder
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Fuji for a compact camera, all in acrylic plastic. One lens in front makes a small
picture, and a prism with a curved last face turns it upright and shows it to the eye. 2 elements, 3
aspheric surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.76854 | 3.38 | 1.492 / 57.5 | element 1, asphere |
| 2 | -5.54264 | 8.38 | air | asphere |
| 3 | 11.08102 | 37.98 | 1.492 / 57.5 | prism and eyepiece in one piece, unfolded |
| 4 | -12.9651 |  | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -37.2327 | 9.2649E-04 | 1.4037E-04 | -1.9492E-05 | 4.0323E-08 |
| 2 | -5.5426 | 9.5024E-05 | 8.2115E-05 | -3.1341E-06 | -2.547E-07 |
| 4 | 2.8109 | 1.6689E-04 | -4.6253E-07 | 8.7889E-07 | -2.828E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | angular magnification |  | -0.34 | 1 | 0.017 | printed | example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the first aspheric term as A H^2. It is A H^4: only with it the light leaves
  with the same -1.02 dioptres in nearly all examples.
- The erecting prism has four mirror faces. It is listed as a block of glass, so the light path is
  unfolded.
- The place of the eye and the field are not printed.
- The patent prints 0.001 for the difference between the last surface and a sphere at a height of 2
  mm. The table gives 0.0001. In the other examples both agree.
- The light leaves with -1.02 dioptres, nearly parallel, for an object far away. This was calculated
  and supports the table.
- The printed angular magnification is that of the whole field. For small angles the table gives
  0.326.
- The table was read by an AI from the text of the patent and traced before it was taken.
