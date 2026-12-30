# Zoom viewfinder with a mirrored-in frame

- lens: US6091545A/embodiment-1
- source: US6091545A
- example: First embodiment
- type: viewfinder
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A real-image viewfinder for a compact camera. A half mirror on a lens of the eyepiece throws the
picture of a frame, printed on a surface behind it, back to the eye, so that the frame appears in
the plane of the image.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 2940 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil of 4 mm
  for drawings.
- Half field: see the table.
- Image plane: none, the light leaves as from an object about 1 m away.

| position | half field (deg) | d2 | d4 | d8 |
|---|---|---|---|---|
| 1 | 31.7 | 1.5 | 20.31 | 14.68 |
| 2 | 16 | 1.91 | 9.06 | 25.51 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.9 | 1.49176 / 57.3 |  |
| 2 | infinity | d2 | air |  |
| 3 | 66.9 | 1.5 | 1.49176 / 57.3 | asphere |
| 4 | 8.36 | d4 | air | asphere |
| 5 | 13.04 | 2.8 | 1.49176 / 57.3 | asphere |
| 6 | -9.62 | 0.2 | air |  |
| 7 | -14.51 | 1.5 | 1.58547 / 29.8 |  |
| 8 | -45.93 | d8 | air | asphere |
| 9 | 11.62 | 3.5 | 1.49176 / 57.3 |  |
| 10 | -40.42 | 9.23 | air | asphere |
| 11 | infinity | 21.7 | 1.49176 / 57.3 | erecting prism, unfolded |
| 12 | infinity | 0.2 | air |  |
| 13 | 12.68 | 2.5 | 1.49176 / 57.3 | asphere |
| 14 | 25.71 | 9 | air | half mirror for the display of the frame |
| 15 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 16 | infinity | 0.5 | air |  |
| 17 | 703.05 | 2.6 | 1.49176 / 57.3 |  |
| 18 | -21.96 |  | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | -3.084E-04 | 2.982E-06 |
| 4 | 0 | -4.881E-04 | 2.188E-07 |
| 5 | 0 | -2.013E-04 | 0 |
| 8 | 0 | 9.833E-05 | -3.877E-06 |
| 10 | 0 | 2.969E-04 | 0 |
| 13 | 0 | -1.085E-04 | 1.738E-07 |
| 18 | 0 | 1.082E-05 | 2.536E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_eyepiece | focal length of the eyepiece, surfaces 13 to 18 |  | 27.1 | mm | 0.2 | printed | table 7 |
| diopter | convergence of the light behind the last surface | position 1, seen from the eye 15 mm behind the last surface | -0.99 | 1/m | 0.04 | printed | table 1 |
| gamma_1 | angular magnification | position 1, small angles, seen from the eye 15 mm behind the last surface | 0.32 |  | 0.006 | printed | table 1 |
| gamma_2 | angular magnification | position 2, small angles, seen from the eye 15 mm behind the last surface | 0.61 |  | 0.006 | printed | table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The way of the light from the frame (from surface 15 back to the half mirror, surface 14, and
  forward again) is not listed as a lens of its own.
- The text does not say where the eye is; 15 mm behind the last surface is a choice. It changes the
  last digit of the values only.
- The prism is listed as a plane block.
- The table was read by an AI from the text of the patent and traced before it was taken.
