# Rigid endoscope, objective and five relay lenses, field 110 degrees

- lens: US5233473A/embodiment-12
- source: US5233473A
- example: Embodiment 12, in text.md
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
- Half field: 55 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2322 | 1.51633 / 64.15 |  |
| 2 | infinity | 0.1548 | air |  |
| 3 | infinity | 0.1548 | 1.78800 / 47.43 |  |
| 4 | 0.7213 | 0.2322 | air |  |
| 5 | infinity | 1.6335 | 1.78800 / 47.43 |  |
| 6 | infinity | 2.3604 | 1.78800 / 47.43 |  |
| 7 | -4.1084 | 0.0774 | air |  |
| 8 | 2.1253 | 1.3699 | 1.63854 / 55.38 |  |
| 9 | -1.3537 | 0.5418 | 1.84666 / 23.88 |  |
| 10 | -4.0287 | 0.0774 | air |  |
| 11 | 16.5772 | 0.5418 | 1.72825 / 28.46 |  |
| 12 | 6.3663 | 1.0758 | 1.77250 / 49.66 |  |
| 13 | -5.2788 | 3.0959 | air | asphere |
| 14 | 12.6161 | 18.5756 | 1.62004 / 36.25 |  |
| 15 | infinity | 1.308 | air |  |
| 16 | 11.9627 | 2.0511 | 1.65160 / 58.67 |  |
| 17 | -2.7027 | 1.0449 | 1.80610 / 40.95 |  |
| 18 | -6.0371 | 2.1749 | air |  |
| 19 | infinity | 18.5756 | 1.62004 / 36.25 |  |
| 20 | -8.804 | 3.0959 | air |  |
| 21 | 8.804 | 18.5756 | 1.62004 / 36.25 |  |
| 22 | infinity | 1.308 | air |  |
| 23 | 11.9627 | 2.0511 | 1.65160 / 58.67 |  |
| 24 | -2.7027 | 1.0449 | 1.80610 / 40.95 |  |
| 25 | -6.0371 | 2.1749 | air |  |
| 26 | infinity | 18.5756 | 1.62004 / 36.25 |  |
| 27 | -8.804 | 3.0959 | air |  |
| 28 | 8.804 | 18.5756 | 1.62004 / 36.25 |  |
| 29 | infinity | 1.308 | air |  |
| 30 | 11.9627 | 2.0511 | 1.65160 / 58.67 |  |
| 31 | -2.7027 | 1.0449 | 1.80610 / 40.95 |  |
| 32 | -6.0371 | 2.1749 | air |  |
| 33 | infinity | 18.5756 | 1.62004 / 36.25 |  |
| 34 | -8.804 | 3.0959 | air |  |
| 35 | 8.804 | 18.5756 | 1.62004 / 36.25 |  |
| 36 | infinity | 1.308 | air |  |
| 37 | 11.9627 | 2.0511 | 1.65160 / 58.67 |  |
| 38 | -2.7027 | 1.0449 | 1.80610 / 40.95 |  |
| 39 | -6.0371 | 2.1749 | air |  |
| 40 | infinity | 18.5756 | 1.62004 / 36.25 |  |
| 41 | -8.804 | 3.0959 | air |  |
| 42 | 8.804 | 18.5756 | 1.62004 / 36.25 |  |
| 43 | infinity | 1.308 | air |  |
| 44 | 11.9627 | 2.0511 | 1.65160 / 58.67 |  |
| 45 | -2.7027 | 1.0449 | 1.80610 / 40.95 |  |
| 46 | -6.0371 | 2.1749 | air |  |
| 47 | infinity | 16.7799 | 1.62004 / 36.25 |  |
| 48 | infinity | 1.6795 | 1.51633 / 64.15 |  |
| 49 | -19.5299 | 1.698314 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | 0 | 7.5715E-02 | 1.1253E-07 | 2.8302E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | without its sign | 0.777 | mm | 0.003108 | printed | Embodiment 12 |
| image_height | image height | half field 55 degrees, without its sign | 0.7585 | mm | 0.0076 | printed | Embodiment 12 |
| distortion | distortion | half field 55 degrees | -30 | % | 1.5 | printed | Embodiment 12 (DT) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The objective is followed by five equal relay lenses, each a pair of glass rods around a cemented
  pair. The last two glasses are the field lens at the end.
- The first radius of the first relay (12.6161) differs from the other relays (8.804). This is meant
  so: the printed focal length needs it.
- The focal length of the whole is negative by the usual rule, because the image has been turned
  over an odd number of times. The patent prints its size. No object distance is printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
