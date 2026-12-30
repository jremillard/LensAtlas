# Viewfinder of a single-lens reflex camera with an electronic sensor, example 4

- lens: US6233097B1/embodiment-4
- source: US6233097B1
- example: Embodiment 4, with the common objective
- type: viewfinder
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

The viewfinder of an Olympus camera with an electronic sensor. The objective is the camera lens
itself; half mirrors in its prism send part of the light to the finder. The first image lies behind
the prism. Two mirrors at a slant, a relay lens between them and a prism turn the image upright, and
an eyepiece shows it to the eye. The mirrors and prisms are laid out straight here, as in the table
of the patent.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.235 | 4.7 | 1.69680 / 55.53 |  |
| 2 | infinity | 1 | air |  |
| 3 | 96.193 | 1.8 | 1.60311 / 60.64 |  |
| 4 | 16.304 | 4.4 | air |  |
| 5 | -164.796 | 1.4 | 1.51633 / 64.14 |  |
| 6 | 14.132 | 6.02 | air |  |
| 7 | 19.023 | 0.2 | 1.84666 / 23.78 |  |
| 8 | 27.718 | 21.8759 | air |  |
| 9 | infinity | 14.825 | air | stop |
| 10 | 27.656 | 4.48 | 1.72916 / 54.68 |  |
| 11 | -20.537 | 0.1 | air |  |
| 12 | -18.827 | 0.9 | 1.84666 / 23.78 |  |
| 13 | -168.916 | 4.5129 | air |  |
| 14 | 55.74 | 4 | 1.56014 / 60.00 | asphere |
| 15 | -20.391 | 1.9405 | air |  |
| 16 | infinity | 3.855 | 1.51633 / 64.14 | prism, laid out straight |
| 17 | infinity | 4.855 | 1.51633 / 64.14 | prism, laid out straight |
| 18 | infinity | 1 | air |  |
| 19 | infinity | 7 | 1.52540 / 56.25 | prism, laid out straight |
| 20 | infinity | 7 | 1.52540 / 56.25 | prism, laid out straight |
| 21 | infinity | 2.9742 | air |  |
| 22 | infinity | 0.479 | air | first image, inside the finder |
| 23 | 14.386 | 4 | 1.49241 / 57.66 |  |
| 24 | -41.772 | 5.7 | air | asphere |
| 25 | infinity | 6.9 | air | folding mirror, laid out straight |
| 26 | 6.25 | 5.1 | 1.69680 / 55.53 |  |
| 27 | -34.327 | 0.71 | air |  |
| 28 | -4.727 | 2.11 | 1.59270 / 35.31 |  |
| 29 | 8.112 | 0.23 | air |  |
| 30 | 14.353 | 5 | 1.69680 / 55.53 |  |
| 31 | -8.44 | 6.72 | air |  |
| 32 | infinity | 6.98 | air | folding mirror, laid out straight |
| 33 | 15.345 | 8.3 | 1.52540 / 56.25 |  |
| 34 | infinity | 6.65 | 1.52540 / 56.25 | reflecting face of the prism, laid out straight |
| 35 | -30.082 | 27.9892 | air |  |
| 36 | 27.718 | 3.5 | 1.49241 / 57.66 |  |
| 37 | -24.798 |  | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 0 | -5.5579E-05 | 2.2107E-07 | -4.2425E-09 | 2.7962E-11 |
| 24 | 0 | -1.5E-04 | 1.2E-06 | 0 | 0 |
| 37 | 0 | 5.6726E-05 | -2.6809E-06 | 3.4328E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf_objective | distance of the first image from surface 21 | object at infinity, surfaces 1 to 21 | 2.9742 | mm | 0.01 | printed | table of the objective |
| m_first_to_second | magnification from the first image to the second (surfaces 23 to 35) | object at surface 22, size only | 1.2324 |  | 0.01 | printed | values for the conditions |
| D_fR | 10.45 mm, the diagonal of the first image, divided by the focal length of the relay lens (surfaces 26 to 31) |  | 0.7512 |  | 0.003 | printed | values for the conditions |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distance from the first image to the finder, the thickness of surface 22, is not printed. With
  0.479 mm the light leaves the eyepiece parallel, and the magnification between the two images is
  then 1.236, as printed.
- The angles of the folding (70 degrees at the two mirrors, 90 degrees in the prism) are printed,
  but not the places of the mirrors in space beyond the distances along the axis.
- The patent also prints m_R/m = 1.8076, the magnification of the relay lens alone divided by the
  one above. Not compared.
- The table was read by an AI from the text of the patent and traced before it was taken.
