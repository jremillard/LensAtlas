# Zoom viewfinder with three lenses, 2.8 times zoom

- lens: US5182592A/table-4
- source: US5182592A
- example: Table 4, in text.md
- type: viewfinder
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Eastman Kodak for a compact camera with a zoom lens. It has only three plastic
lenses. A small upside-down picture is formed between four mirrors, which turn it upright; the
mirrors are left out here, so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | d2 | d4 |
|---|---|---|
| 1 | 24.0833 | 35.5 |
| 2 | 12.1651 | 39.1547 |
| 3 | 4.6981 | 45.367 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -24.1866 | 1 | 1.4918 / 57.4 |  |
| 2 | 14.2806 | d2 | air | asphere |
| 3 | 11.6342 | 2.7 | 1.4918 / 57.4 |  |
| 4 | -13.261 | d4 | air | asphere |
| 5 | 92.0099 | 3.1 | 1.4918 / 57.4 |  |
| 6 | -10.7746 | 22.24 | air | asphere |
| 7 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.581581 | -6.6976E-04 | 3.0536E-05 | -2.0633E-06 | 3.1544E-08 | 2.6902E-09 | -7.8763E-11 |
| 4 | -6.59321 | 6.9506E-05 | -2.2428E-05 | 2.67E-06 | -6.5908E-08 | -2.5406E-09 | 9.6469E-11 |
| 6 | -1.28134 | -7.7865E-06 | 1.4656E-06 | -6.9094E-08 | -1.2694E-10 | 3.3673E-11 | -2.9428E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| zoom_ratio | angular magnification of position 3 divided by that of position 1 |  | 2.8 |  | 0.05 | printed | text, "a 2.8 x real image zoom viewfinder" |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent calls this a 2.8 times zoom finder. The angular magnifications are not printed; the
  table gives 0.395, 0.651, 1.097, a ratio of 2.78.
- The light leaves with -0.4 to -0.9 dioptres for a far object.
- The conic constants are numbered 2, 4 and 6, the numbers of the surfaces.
- The material is named "acrylic" only. The usual index of PMMA, 1.4918, is taken.
- The table was read by an AI from the text of the patent and traced before it was taken.
