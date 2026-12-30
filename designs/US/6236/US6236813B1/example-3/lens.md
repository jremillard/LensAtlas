# Viewfinder with a real picture, 2 elements, magnification 0.363

- lens: US6236813B1/example-3
- source: US6236813B1
- example: Example 3, in text.md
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
| 1 | 10.13173 | 3.38 | 1.492 / 57.5 | element 1, asphere |
| 2 | -6.93417 | 8.327 | air | asphere |
| 3 | 11.01268 | 36.23 | 1.492 / 57.5 | prism and eyepiece in one piece, unfolded |
| 4 | -12.43901 |  | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.555 | 8.6757E-04 | -4.0631E-05 | -1.1482E-05 | 2.5253E-07 |
| 2 | -0.7826 | 3.6427E-04 | 7.0722E-05 | -2.4872E-06 | -4.5E-07 |
| 4 | 0.4534 | 3.007E-04 | -2.464E-05 | 1.1418E-06 | -7.1157E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | angular magnification |  | -0.363 | 1 | 0.0181 | printed | example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the first aspheric term as A H^2. It is A H^4: only with it the light leaves
  with the same -1.02 dioptres in nearly all examples.
- The erecting prism has four mirror faces. It is listed as a block of glass, so the light path is
  unfolded.
- The place of the eye and the field are not printed.
- The patent prints 37.795 for the length of the prism, like in example 2. The patent prints (Np -
  1)/Re - Np/Tp of the prism as -0.00163 for this example, which sets the dioptres of the finder.
  This gives 36.23, and then the light leaves with -1.02 dioptres like in the other examples. With
  37.795 it would be +0.64.
- The light leaves with -1.02 dioptres, nearly parallel, for an object far away. This was calculated
  and supports the table.
- The printed angular magnification is that of the whole field. For small angles the table gives
  0.349.
- The table was read by an AI from the text of the patent and traced before it was taken.
