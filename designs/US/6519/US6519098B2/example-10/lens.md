# Endoscope objective with a gradient-index lens, 2 elements, 1.01 mm

- lens: US6519098B2/example-10
- source: US6519098B2
- example: embodiment 10
- type: endoscope objective
- elements: 2
- surfaces: sphere
- materials: gradient index
- configurations: 1
- object: finite
- focal_length_mm: 1.01
- numerical_aperture: 0.0115
- half_field_deg: 57.6
- wavelength_um: 0.58756, 0.65627, 0.48613
- reading: AI

## Description

A tiny wide-angle objective for the tip of an endoscope. It sees 115.2 degrees with two lenses,
because the index of both lenses changes with the distance from the axis. By Olympus, from the
patent "Objective lens system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- Index and Abbe number are at the d line (587.6 nm).
- Gradient index: n(r) = N0 + N1 r² + N2 r⁴ + N3 r⁶ in the material, where r is the distance from
  the axis in mm. The index does not change along z.

## System

- Object at a distance of 11.8 from surface 1.
- Stop: surface 3.
- Numerical aperture at the object 0.0115.
- Fields, object height in mm as (x, y): (0, 0), (0, 9.77), (0, 13.68), (0, 19.54).
- Wavelengths: 0.58756, 0.65627, 0.48613 um. The main one is 0.58756 um.
- Image: surface 6, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.4395 | gradient 1 |  |
| 2 | sphere | 1.9633 | 1.1006 | air |  |
| 3 | sphere | infinity | 0.7310 | air | stop |
| 4 | sphere | 7.6592 | 2.0532 | gradient 2 |  |
| 5 | sphere | -1.8838 | 2.1196 | air |  |
| 6 | sphere | infinity |  |  | image |

Materials are index / Abbe number. For `gradient` see the next table.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.58756 | 1.65000 | 0.19087 | -0.20292 | 0.10047 |
| 1 | 0.65627 | 1.64443 | 0.19468 | -0.20698 | 0.10248 |
| 1 | 0.48613 | 1.66300 | 0.18196 | -0.19345 | 0.95778e-1 |
| 2 | 0.58756 | 1.72000 | -0.64751e-1 | 0.21345e-1 | -0.39150e-2 |
| 2 | 0.65627 | 1.71568 | -0.66046e-1 | 0.21772e-1 | -0.39933e-2 |
| 2 | 0.48613 | 1.73008 | -0.61729e-1 | 0.20349e-1 | -0.37323e-2 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.01 | mm | 0.005 | printed | head of the table |
| h | image height | object height 19.54 | -0.97 | mm | 0.019 | printed | head of the table |

## Printed but not compared

- Plots of the aberrations: see the PDF.
- The numbers 1/V10, 1/V00 and so on behind the table. See [text.md](../text.md).

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. The spots are 0.0007 mm RMS on the axis and 0.017 mm or less over the field.
- The patent does not print the distance to the image. The last thickness is the calculated paraxial
  focus.
- The object height 19.54 is calculated: from it, the ray at half of the printed 115.2 deg goes
  through the middle of the stop.
- The patent numbers the last lens surface r4 a second time. Here it is surface 5.
