# Viewfinder with real image

- lens: US5936775A/embodiment-2
- source: US5936775A
- example: TABLE 2 in text.md
- type: viewfinder
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Real-image type optical
finder". It has 5 elements and 4 aspheric surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 mm for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.127 | 6 | 1.49176 / 57.4 | element 1, asphere |
| 2 | -8.559 | 45.48 | air | asphere |
| 3 | 25.248 | 4 | 1.7 / 48.1 | element 2 |
| 4 | -7.011 | 1.6 | 1.80518 / 25.4 | element 3 |
| 5 | -19.34 | 49.62 | air |  |
| 6 | -24.413 | 3.5 | 1.49176 / 57.4 | element 4, asphere |
| 7 | -10.233 | 0.5 | air |  |
| 8 | 10.233 | 3.5 | 1.49176 / 57.4 | element 5 |
| 9 | 24.413 | 19.84 | air | asphere |
| 10 | infinity |  | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | -0.001094 | 0 |
| 2 | 0 | -0.0002892 | 0 |
| 6 | 0 | -0.0001092 | 3.45E-07 |
| 9 | 0 | 0.0001092 | -3.45E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_II | focal length of surfaces 3 to 5 |  | 19.193 | mm | 0.23 | printed | TABLE 10 in text.md: L/f_II = 5.95, with L = 114.2 from the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnification 0.640; the light reaches the eye with -0.79
  diopters.
- The patent prints no magnification. The magnification here is calculated.
- The fixed stop is in the second lens group, 0.20 mm behind the front vertex of surface 3, so
  inside the glass. It is not a row of its own.
- The first group forms a picture of the scene, the second group forms it again (relay), and the
  last group is the eyepiece.
- The table was read by an AI from the text of the patent and traced before it was taken.
