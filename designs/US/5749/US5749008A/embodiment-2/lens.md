# Viewfinder with relay lens and movable eyepiece lens, 18.25 mm eyepiece

- lens: US5749008A/embodiment-2
- source: US5749008A
- example: Embodiment 2, tables 2 and 6 in text.md
- type: viewfinder
- elements: 5
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 3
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
- Aperture: 6 mm diameter at the stop.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | d8 | d10 |
|---|---|---|
| 1 | 7.763 | 10.952 |
| 2 | 5.763 | 12.95 |
| 3 | 9.763 | 8.95 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.196 | 2.8 | 1.493 / 57.82 |  |
| 2 | -13.333 | 0.4 | air |  |
| 3 | -12.915 | 1 | 1.626 / 24.01 | asphere |
| 4 | 11.413 | 1.6 | air |  |
| 5 | infinity | 5.4 | air | stop |
| 6 | 20.221 | 3.8 | 1.527 / 56.38 |  |
| 7 | -9.898 | 20.844 | air | asphere |
| 8 | infinity | d8 | air | second image |
| 9 | 23.984 | 3.5 | 1.493 / 57.82 | asphere |
| 10 | -28.571 | d10 | air |  |
| 11 | 31.844 | 3.7 | 1.493 / 57.82 | asphere |
| 12 | -22.954 | 18 | air |  |
| 13 | infinity |  | air | pupil of the eye |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0.908 | -2.19E-04 | 5.37E-06 | 0 |
| 7 | 0.123 | 1.73E-04 | 1.99E-06 | -5.67E-10 |
| 9 | -11.989 | 0 | 0 | 0 |
| 11 | -35.683 | 7.11E-05 | -6.29E-07 | 1.61E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| dioptre_1 | convergence of the light behind the last surface | position 1, at the pupil of the eye | -1 | 1/m | 0.2 | printed | table of the moving lens |
| dioptre_2 | convergence of the light behind the last surface | position 2, at the pupil of the eye | -3.702 | 1/m | 0.2 | printed | table of the moving lens |
| dioptre_3 | convergence of the light behind the last surface | position 3, at the pupil of the eye | 2.824 | 1/m | 0.2 | printed | table of the moving lens |
| f_front | focal length of the first eyepiece lens |  | 27.03 | mm | 0.08 | printed | table of focal lengths |
| f_rear | focal length of the lenses behind it | position 1 | 27.66 | mm | 0.2 | printed | table of focal lengths |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the focal plane of the camera lens. S0 of the table is not a row here, its distance
  is the object distance.
- The two parts of the lens share the second image at surface 8.
- The focal lengths of the eyepiece and the magnification of the relay follow from the table: 18.250
  mm printed, 18.258 mm calculated; -0.36 printed, -0.3603 calculated.
- Position 1 is the table as printed, at -1 dioptre. The others move one lens of the eyepiece.
- The table was read by an AI from the text of the patent and traced before it was taken.
