# Rigid endoscope, objective and five relay lenses, field 60 degrees

- lens: US5233473A/embodiment-9
- source: US5233473A
- example: Embodiment 9, in text.md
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
- Half field: 30 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2229 | 1.51633 / 64.15 |  |
| 2 | infinity | 0.1486 | air |  |
| 3 | infinity | 0.1486 | 1.78800 / 47.43 |  |
| 4 | 0.4928 | 0.2229 | air |  |
| 5 | infinity | 0.6272 | 1.78800 / 47.43 |  |
| 6 | infinity | 1.8617 | 1.78800 / 47.43 |  |
| 7 | -1.8904 | 0.2229 | air |  |
| 8 | 3.6973 | 1.4413 | 1.64000 / 60.09 |  |
| 9 | -1.0904 | 0.3715 | 1.84666 / 23.88 |  |
| 10 | -2.0668 | 1.3967 | air |  |
| 11 | -1.2392 | 0.3715 | 1.72825 / 28.46 |  |
| 12 | infinity | 1.4785 | 1.77250 / 49.66 |  |
| 13 | -1.8872 | 2.9718 | air | asphere |
| 14 | 8.451 | 17.8306 | 1.62004 / 36.25 |  |
| 15 | infinity | 1.2556 | air |  |
| 16 | 11.4829 | 1.9688 | 1.65160 / 58.67 |  |
| 17 | -2.5944 | 1.003 | 1.80610 / 40.95 |  |
| 18 | -5.7949 | 2.0877 | air |  |
| 19 | infinity | 17.8306 | 1.62004 / 36.25 |  |
| 20 | -8.451 | 2.9718 | air |  |
| 21 | 8.451 | 17.8306 | 1.62004 / 36.25 |  |
| 22 | infinity | 1.2556 | air |  |
| 23 | 11.4829 | 1.9688 | 1.65160 / 58.67 |  |
| 24 | -2.5944 | 1.003 | 1.80610 / 40.95 |  |
| 25 | -5.7949 | 2.0877 | air |  |
| 26 | infinity | 17.8306 | 1.62004 / 36.25 |  |
| 27 | -8.451 | 2.9718 | air |  |
| 28 | 8.451 | 17.8306 | 1.62004 / 36.25 |  |
| 29 | infinity | 1.2556 | air |  |
| 30 | 11.4829 | 1.9688 | 1.65160 / 58.67 |  |
| 31 | -2.5944 | 1.003 | 1.80610 / 40.95 |  |
| 32 | -5.7949 | 2.0877 | air |  |
| 33 | infinity | 17.8306 | 1.62004 / 36.25 |  |
| 34 | -8.451 | 2.9718 | air |  |
| 35 | 8.451 | 17.8306 | 1.62004 / 36.25 |  |
| 36 | infinity | 1.2556 | air |  |
| 37 | 11.4829 | 1.9688 | 1.65160 / 58.67 |  |
| 38 | -2.5944 | 1.003 | 1.80610 / 40.95 |  |
| 39 | -5.7949 | 2.0877 | air |  |
| 40 | infinity | 17.8306 | 1.62004 / 36.25 |  |
| 41 | -8.451 | 2.9718 | air |  |
| 42 | 8.451 | 17.8306 | 1.62004 / 36.25 |  |
| 43 | infinity | 1.2556 | air |  |
| 44 | 11.4829 | 1.9688 | 1.65160 / 58.67 |  |
| 45 | -2.5944 | 1.003 | 1.80610 / 40.95 |  |
| 46 | -5.7949 | 2.0877 | air |  |
| 47 | infinity | 16.107 | 1.62004 / 36.25 |  |
| 48 | infinity | 1.6122 | 1.51633 / 64.15 |  |
| 49 | -18.7467 | 1.467855 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | 0 | 4.8214E-02 | 4.8474E-03 | -1.805E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | without its sign | 1.327 | mm | 0.005308 | printed | Embodiment 9 |
| image_height | image height | half field 30 degrees, without its sign | 0.7281 | mm | 0.0073 | printed | Embodiment 9 |
| distortion | distortion | half field 30 degrees | -4.5 | % | 1.5 | printed | Embodiment 9 (DT) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The objective is followed by five equal relay lenses, each a pair of glass rods around a cemented
  pair. The last two glasses are the field lens at the end.
- The relay lenses repeat every seven surfaces, and so do the printed numbers, but for slips in
  surface 20. There the value of the other relays is used.
- The focal length of the whole is negative by the usual rule, because the image has been turned
  over an odd number of times. The patent prints its size. No object distance is printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
