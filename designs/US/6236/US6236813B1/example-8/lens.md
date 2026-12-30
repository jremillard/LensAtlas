# Zoom viewfinder with a real picture, 3 elements, magnification 0.346 to 0.623

- lens: US6236813B1/example-8
- source: US6236813B1
- example: Example 8, in text.md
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
| 1 | -0.346 | 5.7154 | 11.7591 |
| 2 | -0.623 | 1.0853 | 16.1357 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -7.67287 | 1.18 | 1.492 / 57.5 | element 1, asphere |
| 2 | 16.60889 | d2 | air | asphere |
| 3 | 6.70652 | 3.38 | 1.492 / 57.5 | element 2, asphere |
| 4 | -6.93385 | d4 | air | asphere |
| 5 | 10.03707 | 32.26 | 1.492 / 57.5 | prism and eyepiece in one piece, unfolded |
| 6 | -10.87728 |  | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -12.5198 | -1.0009E-03 | -1.8576E-04 | 1.0097E-04 | -2.7671E-05 |
| 2 | -47.9095 | 1.5129E-03 | 1.2394E-05 | 6.0535E-05 | -2.5255E-05 |
| 3 | 0.3479 | -2.3467E-04 | 1.2492E-05 | -8.808E-07 | -1.7212E-07 |
| 4 | -2.4168 | 5.4095E-04 | 3.2099E-05 | 7.6186E-08 | 2.9449E-09 |
| 6 | -0.78457 | 8.3729E-05 | -2.2109E-07 | -9.3781E-08 | -1.809E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification_1 | angular magnification | position 1 | -0.346 | 1 | 0.0173 | printed | example 8 in text.md |
| magnification_2 | angular magnification | position 2 | -0.623 | 1 | 0.0312 | printed | example 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the first aspheric term as A H^2. It is A H^4: only with it the light leaves
  with the same -1.02 dioptres in nearly all examples.
- The erecting prism has four mirror faces. It is listed as a block of glass, so the light path is
  unfolded.
- The place of the eye and the field are not printed.
- The patent prints 1.000 for the thickness of the second lens. Example 9 has the same lens with
  3.380. With 3.380 the light leaves with -1.02 dioptres at both zoom positions like in the other
  examples, and the magnification fits better.
- The light leaves with -1.02, -1.02 dioptres at the 2 zoom positions, nearly parallel, for an
  object far away. This was calculated and supports the table.
- The printed angular magnification is that of the whole field. For small angles the table gives
  0.353, 0.621.
- The table was read by an AI from the text of the patent and traced before it was taken.
