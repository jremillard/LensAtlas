# Rigid endoscope, objective and five relay lenses, field 100 degrees

- lens: US5233473A/embodiment-7
- source: US5233473A
- example: Embodiment 7, in text.md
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
- Half field: 50 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2365 | 1.51633 / 64.15 |  |
| 2 | infinity | 0.1577 | air |  |
| 3 | infinity | 0.1577 | 1.78800 / 47.43 |  |
| 4 | 0.5781 | 0.2365 | air |  |
| 5 | infinity | 0.6587 | 1.78800 / 47.43 |  |
| 6 | infinity | 3.2828 | 1.78800 / 47.43 |  |
| 7 | -1.7834 | 0.0788 | air |  |
| 8 | 3.8305 | 1.3953 | 1.63854 / 55.38 |  |
| 9 | -1.3401 | 0.5518 | 1.84666 / 23.88 |  |
| 10 | -2.3263 | 0.0202 | air |  |
| 11 | -3.4179 | 0.5518 | 1.72825 / 28.46 | asphere |
| 12 | 4.7448 | 1.0957 | 1.77250 / 49.66 |  |
| 13 | 18.8989 | 3.1532 | air |  |
| 14 | 15.2419 | 18.919 | 1.62004 / 36.25 |  |
| 15 | infinity | 1.3322 | air |  |
| 16 | 12.1839 | 2.089 | 1.65160 / 58.67 |  |
| 17 | -2.7527 | 1.0642 | 1.80610 / 40.95 |  |
| 18 | -6.1487 | 2.2151 | air |  |
| 19 | infinity | 18.919 | 1.62004 / 36.25 |  |
| 20 | -8.9668 | 3.1532 | air |  |
| 21 | 8.9668 | 18.919 | 1.62004 / 36.25 |  |
| 22 | infinity | 1.3322 | air |  |
| 23 | 12.1839 | 2.089 | 1.65160 / 58.67 |  |
| 24 | -2.7527 | 1.0642 | 1.80610 / 40.95 |  |
| 25 | -6.1487 | 2.2151 | air |  |
| 26 | infinity | 18.919 | 1.62004 / 36.25 |  |
| 27 | -8.9668 | 3.1532 | air |  |
| 28 | 8.9668 | 18.919 | 1.62004 / 36.25 |  |
| 29 | infinity | 1.3322 | air |  |
| 30 | 12.1839 | 2.089 | 1.65160 / 58.67 |  |
| 31 | -2.7527 | 1.0642 | 1.80610 / 40.95 |  |
| 32 | -6.1487 | 2.2151 | air |  |
| 33 | infinity | 18.919 | 1.62004 / 36.25 |  |
| 34 | -8.9668 | 3.1532 | air |  |
| 35 | 8.9668 | 18.919 | 1.62004 / 36.25 |  |
| 36 | infinity | 1.3322 | air |  |
| 37 | 12.1839 | 2.089 | 1.65160 / 58.67 |  |
| 38 | -2.7527 | 1.0642 | 1.80610 / 40.95 |  |
| 39 | -6.1487 | 2.2151 | air |  |
| 40 | infinity | 18.919 | 1.62004 / 36.25 |  |
| 41 | -8.9668 | 3.1532 | air |  |
| 42 | 8.9668 | 18.919 | 1.62004 / 36.25 |  |
| 43 | infinity | 1.3322 | air |  |
| 44 | 12.1839 | 2.089 | 1.65160 / 58.67 |  |
| 45 | -2.7527 | 1.0642 | 1.80610 / 40.95 |  |
| 46 | -6.1487 | 2.2151 | air |  |
| 47 | infinity | 17.0902 | 1.62004 / 36.25 |  |
| 48 | infinity | 1.7106 | 1.51633 / 64.15 |  |
| 49 | -19.891 | 1.736627 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | -2.3539E-02 | -4.1655E-09 | 7.2219E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | without its sign | 0.875 | mm | 0.0035 | printed | Embodiment 7 |
| image_height | image height | half field 50 degrees, without its sign | 0.7725 | mm | 0.0077 | printed | Embodiment 7 |
| distortion | distortion | half field 50 degrees | -25 | % | 1.5 | printed | Embodiment 7 (DT) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The objective is followed by five equal relay lenses, each a pair of glass rods around a cemented
  pair. The last two glasses are the field lens at the end.
- The first radius of the first relay (15.2419) differs from the other relays (8.9668). This is
  meant so: the printed focal length needs it.
- The focal length of the whole is negative by the usual rule, because the image has been turned
  over an odd number of times. The patent prints its size. No object distance is printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
