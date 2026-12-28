# Endoscope objective with a gradient-index lens, 2 elements, 0.83 mm, with filters

- lens: US6519098B2/example-12
- source: US6519098B2
- example: embodiment 12
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: gradient index, model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.83
- numerical_aperture: 0.0115
- half_field_deg: 64.45
- wavelength_um: 0.58756, 0.65627, 0.48613, 0.43584
- reading: AI

## Description

A tiny wide-angle objective for the tip of an endoscope. It sees 128.9 degrees with two lenses,
because the index of one of them changes with the distance from the axis. By Olympus, from the
patent "Objective lens system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- Index and Abbe number are at the d line (587.6 nm).
- Gradient index: n(r) = N0 + N1 r² + N2 r⁴ + N3 r⁶ in the material, where r is the distance from
  the axis in mm. The index does not change along z.

## System

- Object at a distance of 9.3 from surface 1.
- Stop: surface 3.
- Numerical aperture at the object 0.0115.
- Fields, object height in mm as (x, y): (0, 0), (0, 10.41), (0, 14.58), (0, 20.82).
- Wavelengths: 0.58756, 0.65627, 0.48613, 0.43584 um. The main one is 0.58756 um.
- Image: surface 14, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.3700 | 1.51633 / 64.15 |  |
| 2 | sphere | 1.1462 | 1.7257 | air |  |
| 3 | sphere | infinity | 0.7547 | air | stop |
| 4 | sphere | 3.0329 | 1.2159 | gradient 1 |  |
| 5 | sphere | -1.5583 | 0.0300 | air |  |
| 6 | sphere | infinity | 0.4000 | 1.52287 / 59.89 |  |
| 7 | sphere | infinity | 0.0300 | air |  |
| 8 | sphere | infinity | 0.6200 | 1.52000 / 74.00 |  |
| 9 | sphere | infinity | 0.0300 | air |  |
| 10 | sphere | infinity | 0.4000 | 1.51633 / 64.15 |  |
| 11 | sphere | infinity | 0.0300 | air |  |
| 12 | sphere | infinity | 1.0000 | 1.51633 / 64.15 |  |
| 13 | sphere | infinity | 0 | air |  |
| 14 | sphere | infinity |  |  | image |

Materials are index / Abbe number. For `gradient` see the next table.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.58756 | 1.63300 | -0.82149e-1 | 0.25774e-1 | 0.17638e-1 |
| 1 | 0.65627 | 1.62848 | -0.82067e-1 | 0.25748e-1 | 0.17621e-1 |
| 1 | 0.48613 | 1.64377 | -0.82341e-1 | 0.25834e-1 | 0.17679e-1 |
| 1 | 0.43584 | 1.65257 | -0.82452e-1 | 0.25869e-1 | 0.17703e-1 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.83 | mm | 0.005 | printed | head of the table |
| h | image height | object height 20.82 | -0.8 | mm | 0.016 | printed | head of the table |
| bf | paraxial focus from the last glass, for the object at its distance |  | 0 | mm | 0.03 | printed | the table ends with this surface, so the image is on it. The tolerance is one depth of focus |

## Printed but not compared

- Plots of the aberrations: see the PDF.
- The numbers 1/V10, 1/V00 and so on behind the table. See [text.md](../text.md).

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. The spots are 0.0019 mm RMS on the axis and 0.005 mm or less over the field.
- The object height 20.82 is calculated: from it, the ray at half of the printed 128.9 deg goes
  through the middle of the stop.
