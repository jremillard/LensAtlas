# Viewfinder with a mirrored-in frame

- lens: US6091545A/embodiment-2
- source: US6091545A
- example: Second embodiment
- type: viewfinder
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- half_field_deg: 24.2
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
- Half field: 24.2 degrees.
- Image plane: none, the light leaves as from an object about 1 m away.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -21.13 | 1.5 | 1.49176 / 57.3 | asphere |
| 2 | 8.5 | 8.11 | air |  |
| 3 | 8.56 | 2.8 | 1.49176 / 57.3 | asphere |
| 4 | -9.5 | 0.2 | air |  |
| 5 | -10.6 | 1.5 | 1.58547 / 29.8 |  |
| 6 | -24.35 | 21.33 | air | asphere |
| 7 | 11.11 | 3.33 | 1.49176 / 57.3 |  |
| 8 | -48.32 | 9.23 | air | asphere |
| 9 | infinity | 21.7 | 1.49176 / 57.3 | erecting prism, unfolded |
| 10 | infinity | 0.2 | air |  |
| 11 | 20.39 | 2.5 | 1.49176 / 57.3 | asphere |
| 12 | 30.03 | 9 | air | half mirror for the display of the frame |
| 13 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 14 | infinity | 0.5 | air |  |
| 15 | 55.14 | 2.6 | 1.49176 / 57.3 |  |
| 16 | -24.4 |  | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | 1.649E-04 | 0 |
| 3 | 0 | 1.977E-04 | 0 |
| 6 | 0 | 5.282E-04 | 1.106E-05 |
| 8 | 0 | 3.089E-04 | -9.56E-07 |
| 11 | 0 | -4.724E-05 | 0 |
| 16 | 0 | 7.604E-06 | 1.245E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_eyepiece | focal length of the eyepiece, surfaces 11 to 16 |  | 30 | mm | 0.2 | printed | table 7 |
| diopter | convergence of the light behind the last surface | seen from the eye 15 mm behind the last surface | -1 | 1/m | 0.04 | printed | table 3 |
| gamma | angular magnification | small angles, seen from the eye 15 mm behind the last surface | 0.42 |  | 0.006 | printed | table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The way of the light from the frame (from surface 13 back to the half mirror, surface 12, and
  forward again) is not listed as a lens of its own.
- The text does not say where the eye is; 15 mm behind the last surface is a choice. It changes the
  last digit of the values only.
- The prism is listed as a plane block.
- The table was read by an AI from the text of the patent and traced before it was taken.
