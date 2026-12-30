# Relay lens system for an endoscope, 1:1, numerical aperture 0.1

- lens: US5933275A/embodiment-7
- source: US5933275A
- example: Embodiment 7, in text.md
- type: relay
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -1
- numerical_aperture: 0.1
- wavelength_um: 0.5876
- reading: program

## Description

A relay lens system by Olympus Optical Co., Ltd. from the patent "Optical system for non-flexible
endoscopes". It carries the picture of the objective lens through the tube of the endoscope. 3
groups stand one behind the other, and each one pictures its object at the same size and upside
down. The first 2 groups are alike and have no negative lens. The last one corrects the errors of
all. There are 12 elements with spherical surfaces only.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 4 from surface 1.
- Stop: 0.5 behind surface 19, the middle of the space.
- Numerical aperture at the object 0.1.
- Field: object heights up to 2.18.
- Image: surface 25, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.1053 | 3 | 1.883 / 40.78 |  |
| 2 | -51.1053 | 27.5 | air |  |
| 3 | 26.3094 | 3 | 1.7725 / 49.6 |  |
| 4 | -26.3094 | 27.5 | air |  |
| 5 | 51.1053 | 3 | 1.883 / 40.78 |  |
| 6 | -51.1053 | 4 | air |  |
| 7 | infinity | 4 | air | intermediate image |
| 8 | 51.1053 | 3 | 1.883 / 40.78 |  |
| 9 | -51.1053 | 27.5 | air |  |
| 10 | 26.3094 | 3 | 1.7725 / 49.6 |  |
| 11 | -26.3094 | 27.5 | air |  |
| 12 | 51.1053 | 3 | 1.883 / 40.78 |  |
| 13 | -51.1053 | 4 | air |  |
| 14 | infinity | 4 | air | intermediate image |
| 15 | 51.1053 | 3 | 1.883 / 40.78 |  |
| 16 | -51.1053 | 25.3913 | air |  |
| 17 | 68.257 | 3 | 1.58913 / 61.18 |  |
| 18 | -6.9277 | 1 | 1.84666 / 23.78 |  |
| 19 | -14.8299 | 1 | air |  |
| 20 | 14.8299 | 1 | 1.84666 / 23.78 |  |
| 21 | 6.9277 | 3 | 1.58913 / 61.18 |  |
| 22 | -68.257 | 25.3913 | air |  |
| 23 | 51.1053 | 3 | 1.883 / 40.78 |  |
| 24 | -51.1053 | 4 | air |  |
| 25 | infinity |  | air | image |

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
- The printed total length from the object to the image is 217.78. The table gives the same.
- The table was read by a program and not by a person.
