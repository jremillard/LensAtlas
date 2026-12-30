# 10x microscope objective with gradient glass and an ordinary lens against its color error, embodiment 4

- lens: US5995295A/embodiment-4
- source: US5995295A
- example: Embodiment 4
- type: microscope objective
- elements: 4
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: finite
- numerical_aperture: 0.3
- wavelength_um: 0.5876
- reading: AI

## Description

A finite microscope objective of two pairs, each an ordinary lens cemented to a rod of gradient
glass. The gradient glass does most of the focusing, and a lens of ordinary glass corrects its color
error. From Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at a distance of 8.3488 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.3.
- Field: image heights up to 13.25.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -15.1221 | 2.1659 | 1.48749/70.21 |  |
| 2 | infinity | 11.4031 | gradient 1 |  |
| 3 | infinity | 14.6902 | air |  |
| 4 | -15.1221 | 2.1659 | 1.48749/70.21 |  |
| 5 | infinity | 6.2606 | gradient 2 |  |
| 6 | infinity | 149.9534 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.7432 | -4.4065E-03 | 1.5976E-06 | -1.0847E-09 |
| 1 | 0.4861 | 1.75372 | -4.419E-03 | 1.6028E-06 | -1.088E-09 |
| 1 | 0.6563 | 1.73865 | -4.4012E-03 | 1.5955E-06 | -1.0826E-09 |
| 2 | 0.5876 | 1.7432 | -2.711E-03 | 4.1329E-06 | 3.3007E-09 |
| 2 | 0.4861 | 1.75372 | -2.7356E-03 | 4.1669E-06 | 3.3284E-09 |
| 2 | 0.6563 | 1.73865 | -2.7005E-03 | 4.1183E-06 | 3.2896E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -10 |  | 0.04 | printed | heading of embodiment 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the working distance as 8.2368 mm and no cover glass. With this distance the
  magnification is 10.8. The usual cover glass of 0.17 mm between specimen and lens is optically
  0.112 mm of air. With that added, as here, both microscope objectives of the patent get their
  printed magnification.
- The table was read by an AI from the text of the patent and traced before it was taken.
