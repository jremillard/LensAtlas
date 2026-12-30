# Viewfinder with real image

- lens: US5936775A/embodiment-5
- source: US5936775A
- example: TABLE 5 in text.md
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
| 1 | 8.794 | 4 | 1.49176 / 57.4 | element 1 |
| 2 | -17.088 | 5.14 | air | asphere |
| 3 | -15 | 3.5 | 1.49176 / 57.4 | element 2, asphere |
| 4 | -11.226 | 40.65 | air |  |
| 5 | 11.858 | 3.5 | 1.49176 / 57.4 | element 3, asphere |
| 6 | -6.116 | 0.09 | air |  |
| 7 | -6 | 1.6 | 1.80518 / 25.4 | element 4 |
| 8 | -10.852 | 38.22 | air |  |
| 9 | 170.011 | 3.5 | 1.49176 / 57.4 | element 5, asphere |
| 10 | -14.301 | 0.5 | air |  |
| 11 | 18.062 | 3.5 | 1.49176 / 57.4 | element 6, asphere |
| 12 | -72.678 | 18.81 | air |  |
| 13 | infinity |  | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | 0 | 0.0005575 | 3.122E-06 |
| 3 | 0 | 0.0001487 | 0 |
| 5 | 0 | -3.76E-05 | 2.758E-06 |
| 9 | 0 | 0 | 1.76E-06 |
| 11 | 0 | 0 | -1.96E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_II | focal length of surfaces 5 to 8 |  | 16.409 | mm | 0.197 | printed | TABLE 10 in text.md: L/f_II = 6.35, with L = 104.2 from the table |
| f_c | focal length of surfaces 3 to 4 |  | 70.09 | mm | 0.841 | printed | TABLE 10 in text.md: L_c/f_c = 0.58, with L_c = 40.65 from the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnification 0.638; the light reaches the eye with -0.92
  diopters.
- The patent prints no magnification. The magnification here is calculated.
- The fixed stop is in the second lens group, 0.39 mm behind the front vertex of surface 5, so
  inside the glass. It is not a row of its own.
- The first group forms a picture of the scene, the second group forms it again (relay), and the
  last group is the eyepiece.
- The table was read by an AI from the text of the patent and traced before it was taken.
