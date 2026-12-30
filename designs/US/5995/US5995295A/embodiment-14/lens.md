# 1:1 lens with gradient glass and an ordinary lens against its color error, embodiment 14

- lens: US5995295A/embodiment-14
- source: US5995295A
- example: Embodiment 14
- type: relay lens
- elements: 2
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.05
- half_field_deg: 15.7
- numerical_aperture: 0.085
- wavelength_um: 0.5876
- reading: AI

## Description

A lens that images a near object at natural size. The gradient glass does most of the focusing, and
a lens of ordinary glass corrects its color error. From Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at a distance of 2.85 from surface 1.
- Stop: 2.7369 behind surface 1, as printed in the patent.
- Numerical aperture at the object 0.085.
- Half field: 15.7 degrees.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 8.6295 | gradient 1 |  |
| 2 | infinity | 0.5 | air |  |
| 3 | -1.7937 | 1.4446 | 1.51633/64.15 |  |
| 4 | infinity | 0.09800887 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.6652 | -4E-02 | -2.2554E-04 |
| 1 | 0.4861 | 1.67823 | -4.0147E-02 | -2.2621E-04 |
| 1 | 0.6563 | 1.65981 | -3.9936E-02 | -2.2526E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.05 | mm | 0.0082 | printed | heading of embodiment 14 |
| magnification | magnification |  | -1 |  | 0.004 | printed | heading of embodiment 14 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives an object distance of 2.85 mm and magnification 1.
- Stop: the text puts it inside the gradient lens, 2.7369 mm behind its front surface.
- The table was read by an AI from the text of the patent and traced before it was taken.
