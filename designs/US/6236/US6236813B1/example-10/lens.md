# Zoom viewfinder with a real picture, 3 elements, magnification 0.393 to 0.703

- lens: US6236813B1/example-10
- source: US6236813B1
- example: Example 10, in text.md
- type: viewfinder
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Fuji for a compact camera, all in acrylic plastic. Two lenses in front make a small
picture, and a prism with a curved last face turns it upright and shows it to the eye. 3 elements, 5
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

| position | angular magnification | d2 | d4 |
|---|---|---|---|
| 1 | -0.393 | 5.0259 | 12.9294 |
| 2 | -0.703 | 0.6132 | 17.6946 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -8.65562 | 1.191 | 1.492 / 57.5 | element 1, asphere |
| 2 | 15.50348 | d2 | air | asphere |
| 3 | 8.20737 | 2.785 | 1.492 / 57.5 | element 2, asphere |
| 4 | -6.34761 | d4 | air | asphere |
| 5 | 10.68499 | 32.26 | 1.492 / 57.5 | prism and eyepiece in one piece, unfolded |
| 6 | -10.87797 |  | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1.7661 | 8.6805E-04 | -5.5731E-05 | 6.0987E-06 | -4.6744E-05 |
| 2 | 12.03 | 1.0309E-03 | -2.5303E-04 | 1.8518E-05 | -2.5689E-05 |
| 3 | 0.6419 | -1.3066E-04 | 1.2017E-05 | -7.0653E-06 | -6.7237E-07 |
| 4 | -0.16016 | 5.6238E-04 | 6.4503E-05 | -3.7429E-07 | 1.4459E-08 |
| 6 | -0.65308 | 7.9978E-05 | 7.604E-07 | 1.2438E-08 | -1.1388E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification_1 | angular magnification | position 1 | -0.393 | 1 | 0.0197 | printed | example 10 in text.md |
| magnification_2 | angular magnification | position 2 | -0.703 | 1 | 0.0352 | printed | example 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the first aspheric term as A H^2. It is A H^4: only with it the light leaves
  with the same -1.02 dioptres in nearly all examples.
- The erecting prism has four mirror faces. It is listed as a block of glass, so the light path is
  unfolded.
- The place of the eye and the field are not printed.
- The patent prints 29.896 for the length of the prism, like in example 9. The patent prints (Np -
  1)/Re - Np/Tp of the prism as -0.00102 for this example, which sets the dioptres of the finder.
  This gives 32.26 (the prism of example 8), and then the light leaves with -1.02 dioptres at both
  zoom positions. With 29.896 it would be -4.67.
- The light leaves with -1.02, -1.02 dioptres at the 2 zoom positions, nearly parallel, for an
  object far away. This was calculated and supports the table.
- The printed angular magnification is that of the whole field. For small angles the table gives
  0.397, 0.699.
- The table was read by an AI from the text of the patent and traced before it was taken.
