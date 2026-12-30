# Viewfinder with real image

- lens: US5936775A/embodiment-6
- source: US5936775A
- example: TABLE 6 in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Real-image type optical
finder". It has 7 elements and 5 aspheric surfaces.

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
| 1 | 11.652 | 4 | 1.49176 / 57.4 | element 1 |
| 2 | -12.025 | 6.2 | air | asphere |
| 3 | -18.483 | 3.5 | 1.49176 / 57.4 | element 2 |
| 4 | -8.15 | 35.4 | air | asphere |
| 5 | 11.97 | 3.5 | 1.6968 / 55.5 | element 3 |
| 6 | -11.97 | 1.6 | 1.78472 / 25.7 | element 4 |
| 7 | 70.16 | 5.2 | air |  |
| 8 | 8 | 3.5 | 1.49176 / 57.4 | element 5, asphere |
| 9 | 15.898 | 28.8 | air |  |
| 10 | -42.954 | 3.5 | 1.49176 / 57.4 | element 6, asphere |
| 11 | -10.866 | 0.5 | air |  |
| 12 | 10.866 | 3.5 | 1.49176 / 57.4 | element 7 |
| 13 | 42.954 | 18.29 | air | asphere |
| 14 | infinity |  | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | 0 | 0.000747 | -4.52E-06 |
| 4 | 0 | -7.5E-05 | 1.013E-05 |
| 8 | 0 | -0.0002733 | -4E-06 |
| 10 | 0 | -8.49E-05 | 3.22E-07 |
| 13 | 0 | 8.49E-05 | -3.22E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_II | focal length of surfaces 5 to 9 |  | 14.94 | mm | 0.179 | printed | TABLE 10 in text.md: L/f_II = 6.64, with L = 99.2 from the table |
| f_c | focal length of surfaces 3 to 4 |  | 26.62 | mm | 0.319 | printed | TABLE 10 in text.md: L_c/f_c = 1.33, with L_c = 35.4 from the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnification 0.640; the light reaches the eye with -0.77
  diopters.
- The patent prints no magnification. The magnification here is calculated.
- The fixed stop is in the second lens group, 0.38 mm behind the front vertex of surface 5, so
  inside the glass. It is not a row of its own.
- The first group forms a picture of the scene, the second group forms it again (relay), and the
  last group is the eyepiece.
- The table was read by an AI from the text of the patent and traced before it was taken.
