# 20x microscope objective with gradient glass and an ordinary lens against its color error, embodiment 5

- lens: US5995295A/embodiment-5
- source: US5995295A
- example: Embodiment 5
- type: microscope objective
- elements: 4
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: finite
- numerical_aperture: 0.4
- wavelength_um: 0.5876
- reading: AI

## Description

A finite microscope objective with a rod of gradient glass at the specimen. The gradient glass does
most of the focusing, and a lens of ordinary glass corrects its color error. From Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at a distance of 1.172 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.4.
- Field: image heights up to 10.5.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 21.6063 | gradient 1 |  |
| 2 | infinity | 1.5278 | 1.48749/70.21 |  |
| 3 | 5.3752 | 1.9921 | air |  |
| 4 | -3.7704 | 5.7047 | 1.54814/45.78 |  |
| 5 | -6.7479 | 0.1 | air |  |
| 6 | -15.9975 | 11.3836 | 1.88300/40.78 |  |
| 7 | -20.0917 | 151.3834 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.67 | -7.3239E-03 | 1.3526E-05 | -1.0734E-08 |
| 1 | 0.4861 | 1.68117 | -7.3583E-03 | 1.359E-05 | -1.0785E-08 |
| 1 | 0.6563 | 1.66521 | -7.3091E-03 | 1.3499E-05 | -1.0712E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -20 |  | 0.08 | printed | heading of embodiment 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the working distance as 1.06 mm and no cover glass. With this distance the
  magnification is 26.3. The usual cover glass of 0.17 mm between specimen and lens is optically
  0.112 mm of air. With that added, as here, both microscope objectives of the patent get their
  printed magnification.
- The table was read by an AI from the text of the patent and traced before it was taken.
