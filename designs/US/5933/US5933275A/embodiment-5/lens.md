# Relay lens system for an endoscope, 1:1, numerical aperture 0.1

- lens: US5933275A/embodiment-5
- source: US5933275A
- example: Embodiment 5, in text.md
- type: relay
- elements: 10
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
all. There are 10 elements with spherical surfaces only.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 4 from surface 1.
- Stop: 0.5 behind surface 17, the middle of the space.
- Numerical aperture at the object 0.1.
- Field: object heights up to 2.18.
- Image: surface 21, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.3588 | 48 | 1.6968 / 55.53 |  |
| 2 | -30.0463 | 1 | air |  |
| 3 | 97.2779 | 4 | 1.6968 / 55.53 |  |
| 4 | -97.2779 | 1 | air |  |
| 5 | 30.0463 | 48 | 1.6968 / 55.53 |  |
| 6 | -21.3588 | 4 | air |  |
| 7 | infinity | 4 | air | intermediate image |
| 8 | 21.3588 | 48 | 1.6968 / 55.53 |  |
| 9 | -30.0463 | 1 | air |  |
| 10 | 97.2779 | 4 | 1.6968 / 55.53 |  |
| 11 | -97.2779 | 1 | air |  |
| 12 | 30.0463 | 48 | 1.6968 / 55.53 |  |
| 13 | -21.3588 | 4 | air |  |
| 14 | infinity | 4 | air | intermediate image |
| 15 | 20.5 | 48.0239 | 1.6968 / 55.53 |  |
| 16 | -8.6889 | 1 | 1.78472 / 25.71 |  |
| 17 | -19.8229 | 1 | air |  |
| 18 | 19.8229 | 1 | 1.78472 / 25.71 |  |
| 19 | 8.6889 | 48.0239 | 1.6968 / 55.53 |  |
| 20 | -20.5 | 4 | air |  |
| 21 | infinity |  | air | image |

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
- The printed total length from the object to the image is 327.05. The table gives the same.
- The table was read by a program and not by a person.
