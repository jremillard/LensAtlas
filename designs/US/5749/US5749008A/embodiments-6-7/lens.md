# Viewfinder with relay lens and movable eyepiece lens, 19.5 mm eyepiece

- lens: US5749008A/embodiments-6-7
- source: US5749008A
- example: Embodiments 6 and 7, tables 5, 8 and 9 in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 5
- object: finite
- wavelength_um: 0.5461
- reading: AI

## Description

A viewfinder that looks at the picture of the camera lens through a relay lens and an eyepiece, by
Minolta. The relay lens turns the picture upright. One lens of the eyepiece can be moved to fit the
eye of the user. From the patent "Eyepiece".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent writes aspheres with epsilon = 1 + K.

## System

- Object at a distance of 48.2 from surface 1.
- Stop: surface 5.
- Aperture: 5.8 mm diameter at the stop.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | d10 | d12 | d14 |
|---|---|---|---|
| 1 | 6.80051 | 2.8319 | 15 |
| 2 | 8.801 | 0.843 | 15 |
| 3 | 5.801 | 3.843 | 15 |
| 4 | 6.80051 | 0.843 | 17 |
| 5 | 6.80051 | 3.843 | 14 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.1959 | 2.8 | 1.493 / 57.82 |  |
| 2 | -13.3333 | 0.4 | air |  |
| 3 | -12.915 | 1 | 1.626 / 24.01 | asphere |
| 4 | 11.4129 | 1.6 | air |  |
| 5 | infinity | 5.4 | air | stop |
| 6 | 20.2211 | 3.8 | 1.527 / 56.38 |  |
| 7 | -9.898 | 20.8438 | air | asphere |
| 8 | infinity | 16.1543 | air | second image |
| 9 | 25 | 6 | 1.527 / 56.38 | asphere |
| 10 | -28.5714 | d10 | air |  |
| 11 | 48.662 | 3.8 | 1.716 / 53.94 | asphere |
| 12 | -26.3797 | d12 | air |  |
| 13 | -21.182 | 1 | 1.757 / 24.14 | asphere |
| 14 | -134.573 | d14 | air |  |
| 15 | infinity |  | air | pupil of the eye |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0.908 | -2.19E-04 | 5.37E-06 | 0 |
| 7 | 0.123 | 1.73E-04 | 1.99E-06 | -5.67E-10 |
| 9 | -1.727 | 0 | 0 | 0 |
| 11 | -85.865 | 3.91E-05 | 6.06E-07 | 1.21E-09 |
| 13 | -2.619 | -1.12E-05 | 2.29E-07 | -5.53E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| dioptre_1 | convergence of the light behind the last surface | position 1, at the pupil of the eye | -1 | 1/m | 0.2 | printed | table of the moving lens |
| dioptre_2 | convergence of the light behind the last surface | position 2, at the pupil of the eye | -2.079 | 1/m | 0.2 | printed | table of the moving lens |
| dioptre_3 | convergence of the light behind the last surface | position 3, at the pupil of the eye | -0.43 | 1/m | 0.2 | printed | table of the moving lens |
| dioptre_4 | convergence of the light behind the last surface | position 4, at the pupil of the eye | -2.489 | 1/m | 0.2 | printed | table of the moving lens |
| dioptre_5 | convergence of the light behind the last surface | position 5, at the pupil of the eye | -0.15 | 1/m | 0.2 | printed | table of the moving lens |
| f_front | focal length of the first eyepiece lens |  | 26.3 | mm | 0.08 | printed | table of focal lengths |
| f_rear | focal length of the lenses behind it | position 1 | 65.27 | mm | 0.2 | printed | table of focal lengths |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the focal plane of the camera lens. S0 of the table is not a row here, its distance
  is the object distance.
- The two parts of the lens share the second image at surface 8.
- The focal lengths of the eyepiece and the magnification of the relay follow from the table: 19.500
  mm printed, 19.517 mm calculated; -0.36 printed, -0.3603 calculated.
- Two embodiments have the same table and move different lenses of the eyepiece. Position 1 is the
  table as printed, at -1 dioptre. Positions 2 and 3 are embodiment 6, positions 4 and 5 embodiment
  7.
- Table 5 prints the epsilon of surface 3 as -1.908. Table 2 has the same lens with +1.908. With
  +1.908 all rays leave with about -1.1 dioptres, with -1.908 those at the edge of the pupil with
  +1.3. The plus sign is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
