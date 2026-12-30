# Viewfinder with real image

- lens: US5936775A/embodiment-4
- source: US5936775A
- example: TABLE 4 in text.md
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
| 1 | 11.196 | 4 | 1.49176 / 57.4 | element 1 |
| 2 | -10.528 | 6 | air | asphere |
| 3 | -11.441 | 3.5 | 1.49176 / 57.4 | element 2, asphere |
| 4 | -8.186 | 40.6 | air |  |
| 5 | 19.397 | 3.5 | 1.7 / 48.1 | element 3 |
| 6 | -6.511 | 1.6 | 1.80518 / 25.4 | element 4 |
| 7 | -19.394 | 40 | air |  |
| 8 | 19.725 | 5 | 1.49176 / 57.4 | element 5, asphere |
| 9 | -9.981 | 19.57 | air | asphere |
| 10 | infinity |  | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | 0 | 0.0008267 | -3.663E-06 |
| 3 | 0 | 0.0006278 | -2.018E-05 |
| 8 | 0 | -0.0003034 | -1.166E-06 |
| 9 | 0 | 0 | -1.176E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_II | focal length of surfaces 5 to 7 |  | 16.998 | mm | 0.204 | printed | TABLE 10 in text.md: L/f_II = 6.13, with L = 104.2 from the table |
| f_c | focal length of surfaces 3 to 4 |  | 43.19 | mm | 0.518 | printed | TABLE 10 in text.md: L_c/f_c = 0.94, with L_c = 40.6 from the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnification 0.643; the light reaches the eye with -0.79
  diopters.
- The patent prints no magnification. The magnification here is calculated.
- The fixed stop is in the second lens group, 0.23 mm behind the front vertex of surface 5, so
  inside the glass. It is not a row of its own.
- The first group forms a picture of the scene, the second group forms it again (relay), and the
  last group is the eyepiece.
- The table was read by an AI from the text of the patent and traced before it was taken.
