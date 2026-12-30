# Rigid endoscope, objective and five relay lenses, field 60 degrees

- lens: US5233473A/embodiment-5
- source: US5233473A
- example: Embodiment 5, in text.md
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
| 1 | infinity | 0.2049 | 1.51633 / 64.15 |  |
| 2 | infinity | 0.1366 | air |  |
| 3 | infinity | 0.1366 | 1.78800 / 47.43 |  |
| 4 | 0.8904 | 0.2049 | air |  |
| 5 | infinity | 0.5308 | 1.78800 / 47.43 |  |
| 6 | infinity | 2.884 | 1.78800 / 47.43 |  |
| 7 | -2.2026 | 0.2049 | air |  |
| 8 | -12.5008 | 1.3249 | 1.64000 / 60.09 |  |
| 9 | -1.161 | 0.3415 | 1.84666 / 23.88 |  |
| 10 | -1.9261 | 0.9644 | air |  |
| 11 | 5.0616 | 0.3415 | 1.72825 / 28.46 | asphere |
| 12 | 13.1778 | 1.3591 | 1.77250 / 49.66 |  |
| 13 | 4.1719 | 2.7319 | air |  |
| 14 | 7.7687 | 16.3911 | 1.62004 / 36.25 |  |
| 15 | infinity | 1.1542 | air |  |
| 16 | 10.5559 | 1.8099 | 1.65160 / 58.67 |  |
| 17 | -2.3849 | 0.922 | 1.80610 / 40.95 |  |
| 18 | -5.3271 | 1.9191 | air |  |
| 19 | infinity | 16.3911 | 1.62004 / 36.25 |  |
| 20 | -7.7687 | 2.7319 | air |  |
| 21 | 7.7687 | 16.3911 | 1.62004 / 36.25 |  |
| 22 | infinity | 1.1542 | air |  |
| 23 | 10.5559 | 1.8099 | 1.65160 / 58.67 |  |
| 24 | -2.3849 | 0.922 | 1.80610 / 40.95 |  |
| 25 | -5.3271 | 1.9191 | air |  |
| 26 | infinity | 16.3911 | 1.62004 / 36.25 |  |
| 27 | -7.7687 | 2.7319 | air |  |
| 28 | 7.7687 | 16.3911 | 1.62004 / 36.25 |  |
| 29 | infinity | 1.1542 | air |  |
| 30 | 10.5559 | 1.8099 | 1.65160 / 58.67 |  |
| 31 | -2.3849 | 0.922 | 1.80610 / 40.95 |  |
| 32 | -5.3271 | 1.9191 | air |  |
| 33 | infinity | 16.3911 | 1.62004 / 36.25 |  |
| 34 | -7.7687 | 2.7319 | air |  |
| 35 | 7.7687 | 16.3911 | 1.62004 / 36.25 |  |
| 36 | infinity | 1.1542 | air |  |
| 37 | 10.5559 | 1.8099 | 1.65160 / 58.67 |  |
| 38 | -2.3849 | 0.922 | 1.80610 / 40.95 |  |
| 39 | -5.3271 | 1.9191 | air |  |
| 40 | infinity | 16.3911 | 1.62004 / 36.25 |  |
| 41 | -7.7687 | 2.7319 | air |  |
| 42 | 7.7687 | 16.3911 | 1.62004 / 36.25 |  |
| 43 | infinity | 1.1542 | air |  |
| 44 | 10.5559 | 1.8099 | 1.65160 / 58.67 |  |
| 45 | -2.3849 | 0.922 | 1.80610 / 40.95 |  |
| 46 | -5.3271 | 1.9191 | air |  |
| 47 | infinity | 14.8066 | 1.62004 / 36.25 |  |
| 48 | infinity | 1.482 | 1.51633 / 64.15 |  |
| 49 | -17.2332 | 1.359331 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | -3.1317E-02 | -2.764E-07 | -2.7204E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | without its sign | 1.191 | mm | 0.004764 | printed | Embodiment 5 |
| image_height | image height | half field 30 degrees, without its sign | 0.6693 | mm | 0.0067 | printed | Embodiment 5 |
| distortion | distortion | half field 30 degrees | -2 | % | 1.5 | printed | Embodiment 5 (DT) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The objective is followed by five equal relay lenses, each a pair of glass rods around a cemented
  pair. The last two glasses are the field lens at the end.
- The focal length of the whole is negative by the usual rule, because the image has been turned
  over an odd number of times. The patent prints its size. No object distance is printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
