# Endoscope objective with a gradient-index lens, 2 elements, 0.99 mm

- lens: US6519098B2/example-14
- source: US6519098B2
- example: embodiment 14
- type: endoscope objective
- elements: 2
- surfaces: sphere, even asphere
- materials: gradient index, model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.99
- numerical_aperture: 0.01
- half_field_deg: 54.45
- wavelength_um: 0.58756, 0.65627, 0.48613
- reading: AI

## Description

A tiny wide-angle objective for the tip of an endoscope. It sees 108.9 degrees with two lenses,
because the index of one of them changes with the distance from the axis. By Olympus, from the
patent "Objective lens system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- Index and Abbe number are at the d line (587.6 nm).
- Gradient index: n(r) = N0 + N1 r² + N2 r⁴ + N3 r⁶ in the material, where r is the distance from
  the axis in mm. The index does not change along z.
- Conic and asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and
  r is the distance from the axis. K = 0 is a sphere.

## System

- Object at a distance of 13 from surface 1.
- Stop: surface 3.
- Numerical aperture at the object 0.01.
- Fields, object height in mm as (x, y): (0, 0), (0, 9.61), (0, 13.46), (0, 19.23).
- Wavelengths: 0.58756, 0.65627, 0.48613 um. The main one is 0.58756 um.
- Image: surface 6, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.3500 | 1.53996 / 59.57 |  |
| 2 | even asphere | 2.3039 | 0.7372 | air |  |
| 3 | sphere | infinity | 0.1000 | air | stop |
| 4 | sphere | -1.9109 | 2.4559 | gradient 1 |  |
| 5 | sphere | -1.5046 | 1.5201 | air |  |
| 6 | sphere | infinity |  |  | image |

Materials are index / Abbe number. For `gradient` see the next table.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.58756 | 1.70000 | -0.14024 | 0.31859e-1 | -0.54102e-2 |
| 1 | 0.65627 | 1.69475 | -0.14257 | 0.32390e-1 | -0.55004e-2 |
| 1 | 0.48613 | 1.71225 | -0.13478 | 0.30620e-1 | -0.51998e-2 |

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -0.28151 | 0.21002 | -0.73150e-1 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.99 | mm | 0.005 | printed | head of the table |
| h | image height | object height 19.23 | -1.1 | mm | 0.022 | printed | head of the table |

## Printed but not compared

- Plots of the aberrations: see the PDF.
- The numbers 1/V10, 1/V00 and so on behind the table. See [text.md](../text.md).

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. The spots are 0.0016 mm RMS on the axis and 0.010 mm or less over the field.
- The patent does not print the distance to the image. The last thickness is the calculated paraxial
  focus.
- The object height 19.23 is calculated: from it, the ray at half of the printed 108.9 deg goes
  through the middle of the stop.
- Aspheric coefficients come with P = 1 in the patent, which is a sphere: K = 0.
