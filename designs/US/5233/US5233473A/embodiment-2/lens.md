# Rigid endoscope, objective and five relay lenses, field 86.4 degrees

- lens: US5233473A/embodiment-2
- source: US5233473A
- example: Embodiment 2, in text.md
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
| 1 | infinity | 0.2285 | 1.51633 / 64.15 |  |
| 2 | infinity | 0.1524 | air |  |
| 3 | infinity | 0.1524 | 1.78800 / 47.43 |  |
| 4 | 0.7016 | 0.2285 | air |  |
| 5 | infinity | 0.7016 | 1.78800 / 47.43 |  |
| 6 | infinity | 3.1075 | 1.78800 / 47.43 |  |
| 7 | -1.8861 | 0.0762 | air |  |
| 8 | -10.5334 | 1.0742 | 1.64000 / 60.09 |  |
| 9 | -1.2951 | 0.7847 | 1.84666 / 23.88 |  |
| 10 | -2.0817 | 0.7364 | air | asphere |
| 11 | 3.9154 | 0.4495 | 1.72825 / 28.46 |  |
| 12 | 1.2066 | 0.7847 | 1.77250 / 49.66 |  |
| 13 | 2.1283 | 3.0473 | air |  |
| 14 | 8.6656 | 18.2835 | 1.62004 / 36.25 |  |
| 15 | infinity | 1.2875 | air |  |
| 16 | 11.7746 | 2.0188 | 1.65160 / 58.67 |  |
| 17 | -2.6603 | 1.0284 | 1.80610 / 40.95 |  |
| 18 | -5.9421 | 2.1407 | air |  |
| 19 | infinity | 18.2835 | 1.62004 / 36.25 |  |
| 20 | -8.6656 | 3.0473 | air |  |
| 21 | 8.6656 | 18.2835 | 1.62004 / 36.25 |  |
| 22 | infinity | 1.2875 | air |  |
| 23 | 11.7746 | 2.0188 | 1.65160 / 58.67 |  |
| 24 | -2.6603 | 1.0284 | 1.80610 / 40.95 |  |
| 25 | -5.9421 | 2.1407 | air |  |
| 26 | infinity | 18.2835 | 1.62004 / 36.25 |  |
| 27 | -8.6656 | 3.0473 | air |  |
| 28 | 8.6656 | 18.2835 | 1.62004 / 36.25 |  |
| 29 | infinity | 1.2875 | air |  |
| 30 | 11.7746 | 2.0188 | 1.65160 / 58.67 |  |
| 31 | -2.6603 | 1.0284 | 1.80610 / 40.95 |  |
| 32 | -5.9421 | 2.1407 | air |  |
| 33 | infinity | 18.2835 | 1.62004 / 36.25 |  |
| 34 | -8.6656 | 3.0473 | air |  |
| 35 | 8.6656 | 18.2835 | 1.62004 / 36.25 |  |
| 36 | infinity | 1.2875 | air |  |
| 37 | 11.7746 | 2.0188 | 1.65160 / 58.67 |  |
| 38 | -2.6603 | 1.0284 | 1.80610 / 40.95 |  |
| 39 | -5.9421 | 2.1407 | air |  |
| 40 | infinity | 18.2835 | 1.62004 / 36.25 |  |
| 41 | -8.6656 | 3.0473 | air |  |
| 42 | 8.6656 | 18.2835 | 1.62004 / 36.25 |  |
| 43 | infinity | 1.2875 | air |  |
| 44 | 11.7746 | 2.0188 | 1.65160 / 58.67 |  |
| 45 | -2.6603 | 1.0284 | 1.80610 / 40.95 |  |
| 46 | -5.9421 | 2.1407 | air |  |
| 47 | infinity | 16.5161 | 1.62004 / 36.25 |  |
| 48 | infinity | 1.6531 | 1.51633 / 64.15 |  |
| 49 | -19.2228 | 1.584864 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | 1.8567E-02 | 9.377E-08 | 1.4179E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | without its sign | 0.947 | mm | 0.003788 | printed | Embodiment 2 |
| image_height | image height | half field 43.2 degrees, without its sign | 0.7466 | mm | 0.0075 | printed | Embodiment 2 |
| distortion | distortion | half field 43.2 degrees | -15 | % | 1.5 | printed | Embodiment 2 (DT) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The objective is followed by five equal relay lenses, each a pair of glass rods around a cemented
  pair. The last two glasses are the field lens at the end.
- The relay lenses repeat every seven surfaces, and so do the printed numbers, but for slips in
  surfaces 14, 16. There the value of the other relays is used.
- The focal length of the whole is negative by the usual rule, because the image has been turned
  over an odd number of times. The patent prints its size. No object distance is printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
