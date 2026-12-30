# Viewfinder with relay lens and movable eyepiece lens, 20 mm eyepiece

- lens: US5749008A/embodiments-1-4-5
- source: US5749008A
- example: Embodiments 1, 4 and 5, tables 1, 4, 6, 8 and 9 in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 7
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

- Object at a distance of 46.8 from surface 1.
- Stop: surface 5.
- Aperture: 5.2 mm diameter at the stop.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | d8 | d10 | d12 | d14 |
|---|---|---|---|---|
| 1 | 9.141 | 9.002 | 4.4 | 15 |
| 2 | 7.641 | 10.5 | 4.4 | 15 |
| 3 | 10.641 | 7.5 | 4.4 | 15 |
| 4 | 9.141 | 12 | 1.4 | 15 |
| 5 | 9.141 | 6 | 7.4 | 15 |
| 6 | 9.141 | 9.002 | 2.4 | 17 |
| 7 | 9.141 | 9.002 | 5.4 | 14 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.811 | 3.4 | 1.716 / 53.94 |  |
| 2 | -30.333 | 0.8 | air |  |
| 3 | -10.315 | 1 | 1.588 / 30.36 | asphere |
| 4 | 5.498 | 0.8 | air |  |
| 5 | infinity | 3.4 | air | stop |
| 6 | 32.114 | 2.8 | 1.716 / 53.94 |  |
| 7 | -10.085 | 18.259 | air |  |
| 8 | infinity | d8 | air | second image |
| 9 | 16.952 | 6.8 | 1.527 / 56.38 |  |
| 10 | -17.045 | d10 | air | asphere |
| 11 | 91.881 | 1 | 1.843 / 21.00 |  |
| 12 | 19.106 | d12 | air |  |
| 13 | 25.007 | 3.8 | 1.716 / 53.94 |  |
| 14 | -47.427 | d14 | air |  |
| 15 | infinity |  | air | pupil of the eye |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | -1.6 | -2.7E-04 | 1.32E-05 |
| 10 | -1.9 | 6.1E-05 | 1.2E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| dioptre_1 | convergence of the light behind the last surface | position 1, at the pupil of the eye | -1 | 1/m | 0.2 | printed | table of the moving lens |
| dioptre_2 | convergence of the light behind the last surface | position 2, at the pupil of the eye | -3.881 | 1/m | 0.2 | printed | table of the moving lens |
| dioptre_3 | convergence of the light behind the last surface | position 3, at the pupil of the eye | 2.598 | 1/m | 0.2 | printed | table of the moving lens |
| dioptre_4 | convergence of the light behind the last surface | position 4, at the pupil of the eye | -5.947 | 1/m | 0.2 | printed | table of the moving lens |
| dioptre_5 | convergence of the light behind the last surface | position 5, at the pupil of the eye | 3.572 | 1/m | 0.2 | printed | table of the moving lens |
| dioptre_6 | convergence of the light behind the last surface | position 6, at the pupil of the eye | -4.762 | 1/m | 0.2 | printed | table of the moving lens |
| dioptre_7 | convergence of the light behind the last surface | position 7, at the pupil of the eye | 0.832 | 1/m | 0.2 | printed | table of the moving lens |
| f_front | focal length of the first eyepiece lens |  | 17.31 | mm | 0.08 | printed | table of focal lengths |
| f_rear | focal length of the lenses behind it | position 1 | 64.33 | mm | 0.2 | printed | table of focal lengths |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the focal plane of the camera lens. S0 of the table is not a row here, its distance
  is the object distance.
- The two parts of the lens share the second image at surface 8.
- The focal lengths of the eyepiece and the magnification of the relay follow from the table: 20.000
  mm printed, 20.009 mm calculated; -0.418 printed, -0.4189 calculated.
- Three embodiments have the same table and move different lenses of the eyepiece. Position 1 is the
  table as printed, at -1 dioptre. Positions 2 and 3 are embodiment 1, positions 4 and 5 embodiment
  4, positions 6 and 7 embodiment 5.
- The table was read by an AI from the text of the patent and traced before it was taken.
