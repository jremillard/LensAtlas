# Near-field recording objective with a gradient-index rod, NA 1.025, example 21

- lens: US5949585A/example-21
- source: US5949585A
- example: Example 21, table 3, in text.md
- type: optical disc, gradient-index objective
- elements: 2
- surfaces: plane, sphere, gradient index
- materials: gradient index and refractive index
- configurations: 1
- object: infinity
- focal_length_mm: 0.911
- numerical_aperture: 1.025
- wavelength_um: 0.5876
- reading: AI

## Description

A very small objective for optical discs, by Nippon Sheet Glass: a glass rod whose index falls
from the axis to the rim, with a little plano-convex lens of ordinary glass that touches it. The
second lens raises the aperture. The light comes together on the flat rear face of the second
lens, for recording in the near field: the disc runs less than a quarter of a wavelength behind
it. The aperture counts inside the glass and is larger than 1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the wavelength of the patent, which is not printed.
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at infinity.
- Stop: surface 1.
- Aperture: 2 mm diameter at the stop.
- Field: not given in the text.
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image plane: the rear face of the plano-convex lens, inside the glass, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 2 | 1.4353 | gradient | stop; gradient-index rod |
| 2 | plane | infinity | 0 | air |  |
| 3 | sphere | 1 | 1 | 1.85 | plano-convex lens |

Materials are the refractive index, or the gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 | N4 | N5 | N6 | N7 | N8 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.5876 | 1.7 | -0.104125 | -0.00522967812 | -0.000320317785 | -2.76634447e-05 | -2.67977359e-06 | -2.79414164e-07 | -3.05702626e-08 | -3.46199233e-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.911 | mm | 0.0036 | printed | text.md, table |
| na | numerical aperture at the image | ray through the rim of the stop | 1.025 |  | 0.01 | printed | text.md, table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the index as n(r)² = n0² (1 - (g r)² + h4 (g r)⁴) with n0 = 1.7, g = 0.35, h4 =
  -0.16. The table has the same function as a series in r, calculated from these numbers.
- The patent does not print the wavelength of the index. The d line is assumed here.
- Check with real rays: from the middle to the rim of the aperture they cross the axis within
  0.0020 mm of the printed image plane, and the numerical aperture comes out as 1.025.
- All lengths are divided by the radius of the rod. For a real lens with a rod radius of 0.05 to
  0.5 mm, multiply them by that radius, and divide g by it.
- The stop is given by its radius only. It is taken at the first face of the rod.
- The table was read by an AI from the text of the patent and traced before it was taken.
