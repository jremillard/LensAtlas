# Endoscope objective with a gradient-index lens, 2 elements, 1.06 mm, with filters

- lens: US6519098B2/example-15
- source: US6519098B2
- example: embodiment 15
- type: endoscope objective
- elements: 3
- surfaces: sphere
- materials: gradient index, model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.06
- numerical_aperture: 0.01
- half_field_deg: 49.25
- wavelength_um: 0.58756, 0.65627, 0.48613
- reading: AI

## Description

A tiny wide-angle objective for the tip of an endoscope. It sees 98.5 degrees with two lenses,
because the index of one of them changes with the distance from the axis. By Olympus, from the
patent "Objective lens system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- Index and Abbe number are at the d line (587.6 nm).
- Gradient index: n(r) = N0 + N1 r² + N2 r⁴ + N3 r⁶ in the material, where r is the distance from
  the axis in mm. The index does not change along z.

## System

- Object at a distance of 14 from surface 1.
- Stop: surface 3.
- Numerical aperture at the object 0.01.
- Fields, object height in mm as (x, y): (0, 0), (0, 8.37), (0, 11.72), (0, 16.74).
- Wavelengths: 0.58756, 0.65627, 0.48613 um. The main one is 0.58756 um.
- Image: surface 8, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.3000 | 1.51633 / 64.15 |  |
| 2 | sphere | 1.2020 | 0.4079 | air |  |
| 3 | sphere | infinity | 0.0500 | air | stop |
| 4 | sphere | infinity | 1.8037 | gradient 1 |  |
| 5 | sphere | -1.1988 | 0.2000 | air |  |
| 6 | sphere | infinity | 2.0000 | 1.51633 / 64.15 |  |
| 7 | sphere | infinity | 0 | air |  |
| 8 | sphere | infinity |  |  | image |

Materials are index / Abbe number. For `gradient` see the next table.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.58756 | 1.75000 | -0.10566 | 0.60988e-1 |
| 1 | 0.65627 | 1.74500 | -0.10598 | 0.61170e-1 |
| 1 | 0.48613 | 1.76167 | -0.10492 | 0.60561e-1 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.06 | mm | 0.005 | printed | head of the table |
| h | image height | object height 16.74 | -0.85 | mm | 0.017 | printed | head of the table |
| bf | paraxial focus from the last glass, for the object at its distance |  | 0 | mm | 0.03 | printed | the table ends with this surface, so the image is on it. The tolerance is one depth of focus |

## Printed but not compared

- Plots of the aberrations: see the PDF.
- The numbers 1/V10, 1/V00 and so on behind the table. See [text.md](../text.md).

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. The spots are 0.0020 mm RMS on the axis and 0.003 mm or less over the field.
- The object height 16.74 is calculated: from it, the ray at half of the printed 98.5 deg goes
  through the middle of the stop.
