# Viewfinder with real image

- lens: US5936775A/embodiment-1
- source: US5936775A
- example: TABLE 1 in text.md
- type: viewfinder
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Real-image type optical
finder". It has 4 elements and 4 aspheric surfaces.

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
| 1 | 9.426 | 6 | 1.49176 / 57.4 | element 1, asphere |
| 2 | -9.438 | 50.1 | air | asphere |
| 3 | 19.588 | 4 | 1.6968 / 55.5 | element 2 |
| 4 | -10.415 | 0.68 | air |  |
| 5 | -8.983 | 1.6 | 1.80518 / 25.4 | element 3 |
| 6 | -22.736 | 46.96 | air |  |
| 7 | 16.807 | 5 | 1.49176 / 57.4 | element 4, asphere |
| 8 | -11.618 | 19.12 | air | asphere |
| 9 | infinity |  | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | 0.000119 | 0 |
| 2 | 0 | 0.000912 | 0 |
| 7 | 0 | -0.0002952 | 4.42E-07 |
| 8 | 0 | 0 | -1.82E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_II | focal length of surfaces 3 to 6 |  | 19.955 | mm | 0.239 | printed | TABLE 10 in text.md: L/f_II = 5.73, with L = 114.34 from the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnification 0.642; the light reaches the eye with -0.81
  diopters.
- The patent prints no magnification. The magnification here is calculated.
- The fixed stop is in the second lens group, 0.32 mm behind the front vertex of surface 3, so
  inside the glass. It is not a row of its own.
- The first group forms a picture of the scene, the second group forms it again (relay), and the
  last group is the eyepiece.
- The table was read by an AI from the text of the patent and traced before it was taken.
