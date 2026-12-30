# Viewfinder with relay lens and movable eyepiece lens, 20 mm eyepiece

- lens: US5749008A/embodiment-3
- source: US5749008A
- example: Embodiment 3, tables 3 and 8 in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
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
- Aperture: 5.4 mm diameter at the stop.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | d10 | d12 |
|---|---|---|
| 1 | 11 | 3.3 |
| 2 | 12.5 | 1.8 |
| 3 | 9.5 | 4.8 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.367 | 3.2 | 1.700 / 56.47 |  |
| 2 | -76.191 | 1.3 | air |  |
| 3 | -11.922 | 1 | 1.588 / 30.36 | asphere |
| 4 | 6.47 | 3.6 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | 35.739 | 3.1 | 1.758 / 51.57 |  |
| 7 | -10.981 | 20.312 | air |  |
| 8 | infinity | 7.188 | air | second image |
| 9 | 18.454 | 7.2 | 1.527 / 56.38 |  |
| 10 | -15.463 | d10 | air | asphere |
| 11 | 111.686 | 1 | 1.843 / 21.00 |  |
| 12 | 19.943 | d12 | air |  |
| 13 | 31.126 | 3.8 | 1.758 / 51.57 |  |
| 14 | -31.126 | 13 | air |  |
| 15 | infinity |  | air | pupil of the eye |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | -1.45E-04 | 1.11E-05 |
| 10 | 0 | 9.7E-05 | 2.73E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| dioptre_1 | convergence of the light behind the last surface | position 1, at the pupil of the eye | -1 | 1/m | 0.2 | printed | table of the moving lens |
| dioptre_2 | convergence of the light behind the last surface | position 2, at the pupil of the eye | -3.842 | 1/m | 0.2 | printed | table of the moving lens |
| dioptre_3 | convergence of the light behind the last surface | position 3, at the pupil of the eye | 1.706 | 1/m | 0.2 | printed | table of the moving lens |
| f_front | focal length of the first eyepiece lens |  | 17.22 | mm | 0.08 | printed | table of focal lengths |
| f_rear | focal length of the lenses behind it | position 1 | 50.23 | mm | 0.2 | printed | table of focal lengths |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the focal plane of the camera lens. S0 of the table is not a row here, its distance
  is the object distance.
- The two parts of the lens share the second image at surface 8.
- The focal lengths of the eyepiece and the magnification of the relay follow from the table: 20.000
  mm printed, 20.007 mm calculated; -0.45 printed, -0.4497 calculated.
- Position 1 is the table as printed, at -1 dioptre. The others move one lens of the eyepiece.
- The table was read by an AI from the text of the patent and traced before it was taken.
