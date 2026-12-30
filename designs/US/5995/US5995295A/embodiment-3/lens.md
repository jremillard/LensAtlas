# Endoscope objective with gradient glass and an ordinary lens against its color error, embodiment 3

- lens: US5995295A/embodiment-3
- source: US5995295A
- example: Embodiment 3
- type: endoscope objective
- elements: 3
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.844
- half_field_deg: 64.6
- numerical_aperture: 0.011
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle objective for an endoscope. The gradient glass does most of the focusing, and a lens of
ordinary glass corrects its color error. From Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at a distance of 11 from surface 1.
- Stop: 1 behind surface 3, as printed in the patent.
- Numerical aperture at the object 0.011.
- Half field: 64.6 degrees.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.36 | 1.88300/40.78 |  |
| 2 | 0.68 | 0.8 | air |  |
| 3 | infinity | 3.8 | gradient 1 |  |
| 4 | infinity | 2.8 | 1.51633/64.15 |  |
| 5 | infinity | 0.06884277 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.7 | -1.258E-01 | 7.8E-03 | -4.7E-04 |
| 1 | 0.4861 | 1.71225 | -1.2609E-01 | 7.8182E-03 | -4.711E-04 |
| 1 | 0.6563 | 1.69475 | -1.2567E-01 | 7.7922E-03 | -4.6953E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.844 | mm | 0.00338 | printed | heading of embodiment 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text puts it inside the gradient lens, 1 mm behind its front surface.
- The table was read by an AI from the text of the patent and traced before it was taken.
