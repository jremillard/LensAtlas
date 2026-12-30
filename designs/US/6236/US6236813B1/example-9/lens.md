# Zoom viewfinder with a real picture, 3 elements, magnification 0.373 to 0.671

- lens: US6236813B1/example-9
- source: US6236813B1
- example: Example 9, in text.md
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
| 1 | -0.373 | 5.7154 | 11.7591 |
| 2 | -0.671 | 1.0853 | 16.1357 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -7.67287 | 1.18 | 1.492 / 57.5 | element 1, asphere |
| 2 | 16.60889 | d2 | air | asphere |
| 3 | 6.70652 | 3.38 | 1.492 / 57.5 | element 2, asphere |
| 4 | -6.93385 | d4 | air | asphere |
| 5 | 10.63322 | 29.896 | 1.492 / 57.5 | prism and eyepiece in one piece, unfolded |
| 6 | -10.26975 |  | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -12.5198 | -1.0009E-03 | -1.8576E-04 | 1.0097E-04 | -2.7671E-05 |
| 2 | -47.9095 | 1.5129E-03 | 1.2394E-05 | 6.0535E-05 | -2.5255E-05 |
| 3 | 0.3479 | -2.3467E-04 | 1.2492E-05 | -8.808E-07 | -1.7212E-07 |
| 4 | -2.4168 | 5.4095E-04 | 3.2099E-05 | 7.6186E-08 | 2.9449E-09 |
| 6 | -0.10945 | 1.9764E-04 | -5.7061E-06 | -2.5055E-07 | -4.5828E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification_1 | angular magnification | position 1 | -0.373 | 1 | 0.0186 | printed | example 9 in text.md |
| magnification_2 | angular magnification | position 2 | -0.671 | 1 | 0.0336 | printed | example 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the first aspheric term as A H^2. It is A H^4: only with it the light leaves
  with the same -1.02 dioptres in nearly all examples.
- The erecting prism has four mirror faces. It is listed as a block of glass, so the light path is
  unfolded.
- The place of the eye and the field are not printed.
- The patent prints (Np - 1)/Re - Np/Tp of the prism as -0.002 for this example, which sets the
  dioptres of the finder. The table agrees with it.
- The light leaves with -2.00, -2.00 dioptres at the 2 zoom positions, nearly parallel, for an
  object far away. This was calculated and supports the table.
- The printed angular magnification is that of the whole field. For small angles the table gives
  0.379, 0.657.
- The table was read by an AI from the text of the patent and traced before it was taken.
