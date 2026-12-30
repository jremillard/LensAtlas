# Rigid endoscope, objective and five relay lenses, field 86.4 degrees

- lens: US5233473A/embodiment-6
- source: US5233473A
- example: Embodiment 6, in text.md
- type: endoscope
- elements: 29
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

The whole optical train of a rigid endoscope up to the image in front of the eyepiece. An aspheric
surface in the objective takes away part of the barrel distortion. By Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Aperture: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Half field: 43.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2426 | 1.51633 / 64.15 |  |
| 2 | infinity | 0.1617 | air |  |
| 3 | infinity | 0.1617 | 1.78800 / 47.43 |  |
| 4 | 0.8059 | 0.2426 | air |  |
| 5 | infinity | 0.6783 | 1.78800 / 47.43 |  |
| 6 | infinity | 3.3652 | 1.78800 / 47.43 |  |
| 7 | -2.262 | 0.0809 | air |  |
| 8 | 11.5345 | 1.1403 | 1.64000 / 60.09 |  |
| 9 | -1.3748 | 0.833 | 1.84666 / 23.88 |  |
| 10 | -2.448 | 0.1662 | air |  |
| 11 | 3.3994 | 0.4771 | 1.72825 / 28.46 | asphere |
| 12 | 1.5146 | 0.833 | 1.77250 / 49.66 |  |
| 13 | 2.0195 | 3.2348 | air |  |
| 14 | 9.199 | 19.4089 | 1.62004 / 36.25 |  |
| 15 | infinity | 1.3667 | air |  |
| 16 | 12.4993 | 2.1431 | 1.65160 / 58.67 |  |
| 17 | -2.824 | 1.0918 | 1.80610 / 40.95 |  |
| 18 | -6.3079 | 2.2725 | air |  |
| 19 | infinity | 19.4089 | 1.62004 / 36.25 |  |
| 20 | -9.199 | 3.2348 | air |  |
| 21 | 9.199 | 19.4089 | 1.62004 / 36.25 |  |
| 22 | infinity | 1.3667 | air |  |
| 23 | 12.4993 | 2.1431 | 1.65160 / 58.67 |  |
| 24 | -2.824 | 1.0918 | 1.80610 / 40.95 |  |
| 25 | -6.3079 | 2.2725 | air |  |
| 26 | infinity | 19.4089 | 1.62004 / 36.25 |  |
| 27 | -9.199 | 3.2348 | air |  |
| 28 | 9.199 | 19.4089 | 1.62004 / 36.25 |  |
| 29 | infinity | 1.3667 | air |  |
| 30 | 12.4993 | 2.1431 | 1.65160 / 58.67 |  |
| 31 | -2.824 | 1.0918 | 1.80610 / 40.95 |  |
| 32 | -6.3079 | 2.2725 | air |  |
| 33 | infinity | 19.4089 | 1.62004 / 36.25 |  |
| 34 | -9.199 | 3.2348 | air |  |
| 35 | 9.199 | 19.4089 | 1.62004 / 36.25 |  |
| 36 | infinity | 1.3667 | air |  |
| 37 | 12.4993 | 2.1431 | 1.65160 / 58.67 |  |
| 38 | -2.824 | 1.0918 | 1.80610 / 40.95 |  |
| 39 | -6.3079 | 2.2725 | air |  |
| 40 | infinity | 19.4089 | 1.62004 / 36.25 |  |
| 41 | -9.199 | 3.2348 | air |  |
| 42 | 9.199 | 19.4089 | 1.62004 / 36.25 |  |
| 43 | infinity | 1.3667 | air |  |
| 44 | 12.4993 | 2.1431 | 1.65160 / 58.67 |  |
| 45 | -2.824 | 1.0918 | 1.80610 / 40.95 |  |
| 46 | -6.3079 | 2.2725 | air |  |
| 47 | infinity | 17.5327 | 1.62004 / 36.25 |  |
| 48 | infinity | 1.7548 | 1.51633 / 64.15 |  |
| 49 | -20.406 | 1.689845 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | -2.5247E-02 | -5.7857E-09 | 2.6734E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | without its sign | 0.973 | mm | 0.003892 | printed | Embodiment 6 |
| image_height | image height | half field 43.2 degrees, without its sign | 0.7925 | mm | 0.0079 | printed | Embodiment 6 |
| distortion | distortion | half field 43.2 degrees | -12 | % | 1.5 | printed | Embodiment 6 (DT) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The objective is followed by five equal relay lenses, each a pair of glass rods around a cemented
  pair. The last two glasses are the field lens at the end.
- The text prints d_48 = 8.0000. In the other ten embodiments d_48 is d_47 divided by 9.991, here
  1.7548. Only this gives the printed focal length.
- The focal length of the whole is negative by the usual rule, because the image has been turned
  over an odd number of times. The patent prints its size. No object distance is printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
