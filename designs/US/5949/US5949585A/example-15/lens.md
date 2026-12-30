# Gradient-index disc objective, NA 0.853, example 15

- lens: US5949585A/example-15
- source: US5949585A
- example: Example 15, table 2, in text.md
- type: optical disc, gradient-index objective
- elements: 2
- surfaces: plane, sphere, gradient index
- materials: gradient index and refractive index
- configurations: 1
- object: finite
- focal_length_mm: 1.057
- numerical_aperture: 0.853
- wavelength_um: 0.5876
- reading: AI

## Description

A very small objective for optical discs, by Nippon Sheet Glass: a glass rod whose index falls
from the axis to the rim, with a little plano-convex lens of ordinary glass that touches it. The
second lens raises the aperture.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the wavelength of the patent, which is not printed.
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at a distance of 6 from surface 1.
- Stop: surface 1.
- Aperture: 1.8 mm diameter at the stop.
- Field: not given in the text.
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | plane | infinity | 2.544 | gradient | stop; gradient-index rod |
| 2 | plane | infinity | 0 | air |  |
| 3 | sphere | 1.184 | 0.8 | 1.893 | plano-convex lens |
| 4 | plane | infinity | 0.373 | air |  |

Materials are the refractive index, or the gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 | N4 | N5 | N6 | N7 | N8 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.5876 | 1.682 | -0.114511401 | 0.0132843728 | 0.00969371171 | 0.000607493002 | -3.52021437e-05 | -3.5127963e-05 | -5.61461111e-06 | -1.16340479e-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.057 | mm | 0.0042 | printed | text.md, table |
| na | numerical aperture at the image | ray through the rim of the stop | 0.853 |  | 0.01 | printed | text.md, table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the index as n(r)² = n0² (1 - (g r)² + h4 (g r)⁴ + h6 (g r)⁶) with n0 = 1.682,
  g = 0.369, h4 = 1.102, h6 = 4.14. The table has the same function as a series in r, calculated
  from these numbers.
- The patent does not print the wavelength of the index. The d line is assumed here.
- Check with real rays: from the middle to the rim of the aperture they cross the axis within
  0.0161 mm of the printed image plane, and the numerical aperture comes out as 0.854.
- All lengths are divided by the radius of the rod. For a real lens with a rod radius of 0.05 to
  0.5 mm, multiply them by that radius, and divide g by it.
- The stop is given by its radius only. It is taken at the first face of the rod.
- h6 is told in the text, not in the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
