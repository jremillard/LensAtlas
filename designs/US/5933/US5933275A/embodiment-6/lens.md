# Relay lens system for an endoscope, 1:1, numerical aperture 0.083

- lens: US5933275A/embodiment-6
- source: US5933275A
- example: Embodiment 6, in text.md
- type: relay
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -1
- numerical_aperture: 0.083
- wavelength_um: 0.5876
- reading: program

## Description

A relay lens system by Olympus Optical Co., Ltd. from the patent "Optical system for non-flexible
endoscopes". It carries the picture of the objective lens through the tube of the endoscope. 5
groups stand one behind the other, and each one pictures its object at the same size and upside
down. The first 4 groups are alike and have no negative lens. The last one corrects the errors of
all. There are 18 elements with spherical surfaces only.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 2 from surface 1.
- Stop: 1.1288 behind surface 32, the middle of the space.
- Numerical aperture at the object 0.083.
- Field: object heights up to 1.23.
- Image: surface 37, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.942 | 26.01 | 1.62004 / 36.26 |  |
| 2 | infinity | 2.3343 | air |  |
| 3 | 18.2085 | 3 | 1.883 / 40.78 |  |
| 4 | -18.2085 | 2.3343 | air |  |
| 5 | infinity | 26.01 | 1.62004 / 36.26 |  |
| 6 | -11.942 | 2 | air |  |
| 7 | infinity | 2 | air | intermediate image |
| 8 | 11.942 | 26.01 | 1.62004 / 36.26 |  |
| 9 | infinity | 2.3343 | air |  |
| 10 | 18.2085 | 3 | 1.883 / 40.78 |  |
| 11 | -18.2085 | 2.3343 | air |  |
| 12 | infinity | 26.01 | 1.62004 / 36.26 |  |
| 13 | -11.942 | 2 | air |  |
| 14 | infinity | 2 | air | intermediate image |
| 15 | 11.942 | 26.01 | 1.62004 / 36.26 |  |
| 16 | infinity | 2.3343 | air |  |
| 17 | 18.2085 | 3 | 1.883 / 40.78 |  |
| 18 | -18.2085 | 2.3343 | air |  |
| 19 | infinity | 26.01 | 1.62004 / 36.26 |  |
| 20 | -11.942 | 2 | air |  |
| 21 | infinity | 2 | air | intermediate image |
| 22 | 11.942 | 26.01 | 1.62004 / 36.26 |  |
| 23 | infinity | 2.3343 | air |  |
| 24 | 18.2085 | 3 | 1.883 / 40.78 |  |
| 25 | -18.2085 | 2.3343 | air |  |
| 26 | infinity | 26.01 | 1.62004 / 36.26 |  |
| 27 | -11.942 | 2 | air |  |
| 28 | infinity | 2 | air | intermediate image |
| 29 | 11.942 | 26.01 | 1.62004 / 36.26 |  |
| 30 | infinity | 2.5 | 1.6968 / 55.53 |  |
| 31 | -3.0905 | 1 | 1.80518 / 25.43 |  |
| 32 | -9.8439 | 2.2576 | air |  |
| 33 | 9.8439 | 1 | 1.80518 / 25.43 |  |
| 34 | 3.0905 | 2.5 | 1.6968 / 55.53 |  |
| 35 | infinity | 26.01 | 1.62004 / 36.26 |  |
| 36 | -11.942 | 2 | air |  |
| 37 | infinity |  | air | image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification | paraxial | -1 |  | 0.004 | printed | printed with the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the patent does not mark it. It says that the pupils on both sides are at infinity, so the
  stop is in the middle of a group. The middle of the last group is taken.
- The printed total length from the object to the image is 320.03. The table gives the same.
- The table was read by a program and not by a person.
