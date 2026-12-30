# Zoom viewfinder with a picture inside, ordinary photography, 5 elements

- lens: US5552931A/setting-1
- source: US5552931A
- example: Setting 1 in text.md
- type: viewfinder
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Olympuus Optical Co., Ltd from the patent "Finder optical system". It has 5
elements and 5 aspheric surfaces and shows the scene  times as large as the bare eye sees it.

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

| position | d2 | d4 | d6 |
|---|---|---|---|
| 1 | 7.8313 | 2.8154 | 0.4449 |
| 2 | 1.7923 | 2.4018 | 6.8975 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -30.4658 | 1 | 1.58362 / 30.37 | element 1 |
| 2 | 10.5864 | d2 | air | asphere |
| 3 | 4.4859 | 2.65 | 1.4923 / 57.71 | element 2, asphere |
| 4 | 5.4225 | d4 | air |  |
| 5 | 8.9894 | 2.8 | 1.4923 / 57.71 | element 3, asphere |
| 6 | -15.5571 | d6 | air |  |
| 7 | infinity | 7.5 | 1.4923 / 57.71 | plate or prism, drawn straight |
| 8 | infinity | 8.807 | air |  |
| 9 | 11.884 | 9 | 1.4923 / 57.71 | element 4 |
| 10 | infinity | 0.5 | air |  |
| 11 | infinity | 20.8 | 1.4923 / 57.71 | plate or prism, drawn straight |
| 12 | infinity | 2.89 | air |  |
| 13 | 23.1928 | 4.5 | 1.4923 / 57.71 | element 5, asphere |
| 14 | -24.913 | 15 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -5.1017E-04 | 5.443E-05 | -3.2024E-06 |
| 3 | 0 | -1.188E-03 | -1.2168E-05 | -8.0056E-07 |
| 5 | 0 | -4.6817E-04 | -6.6619E-06 | 5.0073E-07 |
| 13 | 0 | -3.3145E-04 | -6.5046E-06 | -1.1819E-07 |
| 14 | 0 | -2.9939E-04 | -7.4577E-06 | 4.8486E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| eyepiece_condition | (8.807 mm - 0.700 mm) divided by the focal length of surfaces 9 to 14 of setting 1 |  | 0.33 |  | 0.006 | printed | text.md |
| f_times_m_ratio | focal length of the last lens times magnification, setting 1 divided by setting 2 |  | 1.36 |  | 0.04 | printed | text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 0.407, 0.732 in the positions 1 to 2; the
  light reaches the eye with -0.50 diopters. The picture is upside down in the calculation (minus
  sign); the prism of the real finder turns it upright.
- No magnification is printed. Both settings and both ends of the zoom give -0.50 diopters, and the
  two printed conditions follow: 0.326 for 0.33 and 1.343 for 1.36.
- The blocks of glass are prisms, drawn straight. Between ordinary and panoramic pictures the light
  takes another way through the prisms to a second eyepiece.
- The first condition compares the two settings, see [setting-2](../setting-2/lens.md).
- The table was read by an AI from the text of the patent and traced before it was taken.
