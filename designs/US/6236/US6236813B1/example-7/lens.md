# Viewfinder with a real picture, 3 elements, magnification 0.389

- lens: US6236813B1/example-7
- source: US6236813B1
- example: Example 7, in text.md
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
| 1 | 9.82963 | 4.652 | 1.492 / 57.5 | element 1, asphere |
| 2 | -9.15623 | 8.176 | air | asphere |
| 3 | infinity | 1 | 1.492 / 57.5 | plate |
| 4 | infinity | 0.5 | air |  |
| 5 | 16.97681 | 39.405 | 1.492 / 57.5 | prism and eyepiece in one piece, unfolded |
| 6 | -13.617 |  | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1.8735 | -6.0547E-04 | -1.7789E-04 | 1.0911E-05 | 1.0911E-05 |
| 2 | -1.0396 | -3.1502E-04 | -8.5439E-05 | 2.4274E-06 | -9.8164E-09 |
| 6 | -1.6867 | 6.4018E-06 | -9.5227E-07 | -1.0964E-07 | 2.8866E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | angular magnification |  | -0.389 | 1 | 0.0195 | printed | example 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the first aspheric term as A H^2. It is A H^4: only with it the light leaves
  with the same -1.02 dioptres in nearly all examples.
- The erecting prism has four mirror faces. It is listed as a block of glass, so the light path is
  unfolded.
- The place of the eye and the field are not printed.
- The column of the last surface is headed "4" in the table of aspheric terms. It belongs to surface
  6. The terms C and D of surface 1 are printed with the same number, 0.10911E-4. For D it is
  probably a misprint, the right number is not known, and it is kept as printed.
- The light leaves with -1.02 dioptres, nearly parallel, for an object far away. This was calculated
  and supports the table.
- The printed angular magnification is that of the whole field. For small angles the table gives
  0.370.
- The table was read by an AI from the text of the patent and traced before it was taken.
