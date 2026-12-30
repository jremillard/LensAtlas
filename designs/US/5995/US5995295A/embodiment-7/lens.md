# Endoscope objective with gradient glass and an ordinary lens against its color error, embodiment 7

- lens: US5995295A/embodiment-7
- source: US5995295A
- example: Embodiment 7
- type: endoscope objective
- elements: 3
- surfaces: sphere, even asphere
- materials: radial gradient index, model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.18
- half_field_deg: 37.4
- numerical_aperture: 0.01
- wavelength_um: 0.5876
- reading: AI

## Description

An objective for an endoscope. The gradient glass does most of the focusing, and a lens of ordinary
glass corrects its color error. From Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at a distance of 15 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.01.
- Half field: 37.4 degrees.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3 | 1.51633/64.15 |  |
| 2 | 1.1693 | 0.3 | air |  |
| 3 | infinity | 1.5926 | gradient 1 |  |
| 4 | infinity | 0.8325 | 1.51633/64.15 |  |
| 5 | -0.9417 | 1.376537 | air | asphere |

Materials are index / Abbe number, or a gradient glass of the table below.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | 3.8208E-01 | -8.7563E-01 | 1.0053E+00 |

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.62 | -1.753E-01 | -1.8627E-01 | 7.4637E-01 |
| 1 | 0.4861 | 1.62868 | -1.7529E-01 | -1.8626E-01 | 7.4635E-01 |
| 1 | 0.6563 | 1.61628 | -1.753E-01 | -1.8627E-01 | 7.4638E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.18 | mm | 0.005 | printed | heading of embodiment 7 (tolerance: the rounding of the printed value) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
