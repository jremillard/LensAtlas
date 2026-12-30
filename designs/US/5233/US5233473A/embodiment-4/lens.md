# Rigid endoscope, objective and five relay lenses, field 110 degrees

- lens: US5233473A/embodiment-4
- source: US5233473A
- example: Embodiment 4, in text.md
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
| 1 | infinity | 0.226 | 1.51633 / 64.15 |  |
| 2 | infinity | 0.1507 | air |  |
| 3 | infinity | 0.1507 | 1.78800 / 47.43 |  |
| 4 | 0.4115 | 0.226 | air |  |
| 5 | infinity | 0.3574 | 1.78800 / 47.43 |  |
| 6 | infinity | 3.4091 | 1.78800 / 47.43 |  |
| 7 | -2.0163 | 0.0753 | air |  |
| 8 | 5.0184 | 1.3334 | 1.63854 / 55.38 |  |
| 9 | -1.8171 | 0.5273 | 1.84666 / 23.88 |  |
| 10 | -2.2332 | 0.4631 | air | asphere |
| 11 | -6.0563 | 0.5273 | 1.72825 / 28.46 |  |
| 12 | 1.0686 | 1.0471 | 1.77250 / 49.66 |  |
| 13 | 3.6977 | 3.0132 | air |  |
| 14 | 8.5689 | 18.0794 | 1.62004 / 36.25 |  |
| 15 | infinity | 1.2731 | air |  |
| 16 | 11.6431 | 1.9963 | 1.65160 / 58.67 |  |
| 17 | -2.6305 | 1.017 | 1.80610 / 40.95 |  |
| 18 | -5.8758 | 2.1168 | air |  |
| 19 | infinity | 18.0794 | 1.62004 / 36.25 |  |
| 20 | -8.5689 | 3.0132 | air |  |
| 21 | 8.5689 | 18.0794 | 1.62004 / 36.25 |  |
| 22 | infinity | 1.2731 | air |  |
| 23 | 11.6431 | 1.9963 | 1.65160 / 58.67 |  |
| 24 | -2.6305 | 1.017 | 1.80610 / 40.95 |  |
| 25 | -5.8758 | 2.1168 | air |  |
| 26 | infinity | 18.0794 | 1.62004 / 36.25 |  |
| 27 | -8.5689 | 3.0132 | air |  |
| 28 | 8.5689 | 18.0794 | 1.62004 / 36.25 |  |
| 29 | infinity | 1.2731 | air |  |
| 30 | 11.6431 | 1.9963 | 1.65160 / 58.67 |  |
| 31 | -2.6305 | 1.017 | 1.80610 / 40.95 |  |
| 32 | -5.8758 | 2.1168 | air |  |
| 33 | infinity | 18.0794 | 1.62004 / 36.25 |  |
| 34 | -8.5689 | 3.0132 | air |  |
| 35 | 8.5689 | 18.0794 | 1.62004 / 36.25 |  |
| 36 | infinity | 1.2731 | air |  |
| 37 | 11.6431 | 1.9963 | 1.65160 / 58.67 |  |
| 38 | -2.6305 | 1.017 | 1.80610 / 40.95 |  |
| 39 | -5.8758 | 2.1168 | air |  |
| 40 | infinity | 18.0794 | 1.62004 / 36.25 |  |
| 41 | -8.5689 | 3.0132 | air |  |
| 42 | 8.5689 | 18.0794 | 1.62004 / 36.25 |  |
| 43 | infinity | 1.2731 | air |  |
| 44 | 11.6431 | 1.9963 | 1.65160 / 58.67 |  |
| 45 | -2.6305 | 1.017 | 1.80610 / 40.95 |  |
| 46 | -5.8758 | 2.1168 | air |  |
| 47 | infinity | 16.3317 | 1.62004 / 36.25 |  |
| 48 | infinity | 1.6346 | 1.51633 / 64.15 |  |
| 49 | -19.0082 | 1.593451 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | 2.8058E-02 | -4.1412E-07 | -2.3294E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | without its sign | 0.771 | mm | 0.003084 | printed | Embodiment 4 |
| image_height | image height | half field 55 degrees, without its sign | 0.7382 | mm | 0.0074 | printed | Embodiment 4 |
| distortion | distortion | half field 55 degrees | -32 | % | 1.5 | printed | Embodiment 4 (DT) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The objective is followed by five equal relay lenses, each a pair of glass rods around a cemented
  pair. The last two glasses are the field lens at the end.
- The text prints d_48 = 8.0000. In the other ten embodiments d_48 is d_47 divided by 9.991, here
  1.6346. Only this gives the printed focal length.
- The focal length of the whole is negative by the usual rule, because the image has been turned
  over an odd number of times. The patent prints its size. No object distance is printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
