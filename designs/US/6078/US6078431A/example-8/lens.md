# Gradient-index disc objective, one rod lens, NA 0.768, example 8

- lens: US6078431A/example-8
- source: US6078431A
- example: Example 8, table 1, in text.md
- type: optical disc, gradient-index objective
- elements: 1
- surfaces: plane, sphere, gradient index
- materials: gradient index
- configurations: 1
- object: finite
- focal_length_mm: 0.1421
- numerical_aperture: 0.768
- wavelength_um: 0.5876
- reading: AI

## Description

A tiny objective for optical discs, by Nippon Sheet Glass. It is a glass rod, thinner than a
match, whose index falls from the axis to the rim, so the rod itself collects the light. One end
is ground to a sphere, which raises the aperture above 0.6 and takes away the spherical
aberration. It takes light straight from a glass fiber or a laser.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the wavelength of the patent, which is not printed.
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at a distance of 0.8 from surface 1.
- Stop: surface 1.
- Aperture: 0.226 mm diameter at the stop.
- Field: not given in the text.
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 0.14 | 0.244 | gradient | stop; gradient-index rod |
| 2 | plane | infinity | 0.04 | air |  |

Materials are the refractive index, or the gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 | N4 | N5 | N6 | N7 | N8 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.5876 | 1.6 | -9.8 | -30.0125 | 13492.8697 | 82362.3424 | 757566.067 | -50707949.3 | -990941128 | -1.55291333e+10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.1421 | mm | 0.00057 | printed | text.md, table |
| na | numerical aperture at the image | ray through the rim of the stop | 0.768 |  | 0.01 | printed | text.md, table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the index as n(r)² = n0² (1 - (g r)² + h4 (g r)⁴ + h6 (g r)⁶) with n0 = 1.6, g
  = 3.5, h4 = 0, h6 = 9.3. The table has the same function as a series in r, calculated from these
  numbers.
- The patent does not print the wavelength of the index. The d line is assumed here.
- Check with real rays: from the middle to the rim of the aperture they cross the axis within
  0.0082 mm of the printed image plane, and the numerical aperture comes out as 0.783.
- The radius of the rod that works as a lens is 0.125 mm.
- The stop is given by its radius only. It is taken at the first face of the rod.
- The table was read by an AI from the text of the patent and traced before it was taken.
