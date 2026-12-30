# Viewfinder with real image

- lens: US5936775A/embodiment-3
- source: US5936775A
- example: TABLE 3 in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Real-image type optical
finder". It has 6 elements and 4 aspheric surfaces.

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
| 1 | 9.466 | 4 | 1.49176 / 57.4 | element 1 |
| 2 | -9.545 | 45.98 | air | asphere |
| 3 | 18.2 | 3.5 | 1.6968 / 55.5 | element 2 |
| 4 | -9.164 | 1.6 | 1.76182 / 26.6 | element 3 |
| 5 | -32.17 | 2.46 | air |  |
| 6 | 9.02 | 3 | 1.49176 / 57.4 | element 4, asphere |
| 7 | 8 | 36.16 | air |  |
| 8 | -18.723 | 3.5 | 1.49176 / 57.4 | element 5, asphere |
| 9 | -8.747 | 0.5 | air |  |
| 10 | 8.747 | 3.5 | 1.49176 / 57.4 | element 6 |
| 11 | 18.723 | 18.36 | air | asphere |
| 12 | infinity |  | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | 0 | 0.00074 | -1.2268E-06 |
| 6 | 0 | -9.1E-05 | -9.69E-07 |
| 8 | 0 | -0.0001408 | -1.359E-06 |
| 11 | 0 | 0.0001408 | 1.359E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_II | focal length of surfaces 3 to 7 |  | 16.888 | mm | 0.203 | printed | TABLE 10 in text.md: L/f_II = 6.17, with L = 104.2 from the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnification 0.642; the light reaches the eye with -0.80
  diopters.
- The patent prints no magnification. The magnification here is calculated.
- The fixed stop is in the second lens group, 0.25 mm behind the front vertex of surface 3, so
  inside the glass. It is not a row of its own.
- The first group forms a picture of the scene, the second group forms it again (relay), and the
  last group is the eyepiece.
- The table was read by an AI from the text of the patent and traced before it was taken.
