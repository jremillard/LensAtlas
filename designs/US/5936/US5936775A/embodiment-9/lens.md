# Viewfinder with real image

- lens: US5936775A/embodiment-9
- source: US5936775A
- example: TABLE 9 in text.md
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
finder". It has 6 elements and 5 aspheric surfaces.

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
| 1 | 8.166 | 4 | 1.49176 / 57.4 | element 1 |
| 2 | -8.905 | 14.8 | air | asphere |
| 3 | -105.68 | 2.5 | 1.49176 / 57.4 | element 2 |
| 4 | -10.198 | 25.7 | air | asphere |
| 5 | 15.528 | 3 | 1.6968 / 55.5 | element 3 |
| 6 | -14.337 | 1.6 | 1.80518 / 25.4 | element 4 |
| 7 | 55.549 | 7.2 | air |  |
| 8 | 9 | 3 | 1.49176 / 57.4 | element 5, asphere |
| 9 | 30.731 | 37.4 | air |  |
| 10 | 10.721 | 5 | 1.49176 / 57.4 | element 6, asphere |
| 11 | -23.604 | 19.61 | air | asphere |
| 12 | infinity |  | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | 0 | 0.00123 | 0 |
| 4 | 0 | 0.001153 | 1.255E-06 |
| 8 | 0 | -0.000163 | -1.433E-06 |
| 10 | 0 | 0 | -6.59E-07 |
| 11 | 0 | 0 | 1.12E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_II | focal length of surfaces 5 to 9 |  | 18.377 | mm | 0.221 | printed | TABLE 10 in text.md: L/f_II = 5.67, with L = 104.2 from the table |
| f_c | focal length of surfaces 3 to 4 |  | 22.74 | mm | 0.273 | printed | TABLE 10 in text.md: L_c/f_c = 1.13, with L_c = 25.7 from the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnification 0.646; the light reaches the eye with -0.79
  diopters.
- The patent prints no magnification. The magnification here is calculated.
- The fixed stop is in the second lens group, 0.33 mm behind the front vertex of surface 5, so
  inside the glass. It is not a row of its own.
- The first group forms a picture of the scene, the second group forms it again (relay), and the
  last group is the eyepiece.
- The table was read by an AI from the text of the patent and traced before it was taken.
