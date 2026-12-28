# Endoscope objective with a gradient-index lens, 2 elements, 1.04 mm

- lens: US6519098B2/example-13
- source: US6519098B2
- example: embodiment 13
- type: endoscope objective
- elements: 2
- surfaces: sphere
- materials: gradient index, model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.04
- numerical_aperture: 0.01
- half_field_deg: 70.25
- wavelength_um: 0.58756, 0.65627, 0.48613
- reading: AI

## Description

A tiny wide-angle objective for the tip of an endoscope. It sees 140.5 degrees with two lenses,
because the index of one of them changes with the distance from the axis. By Olympus, from the
patent "Objective lens system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- Index and Abbe number are at the d line (587.6 nm).
- Gradient index: n(r) = N0 + N1 r² + N2 r⁴ + N3 r⁶ in the material, where r is the distance from
  the axis in mm. The index does not change along z.

## System

- Object at a distance of 13 from surface 1.
- Stop: surface 3.
- Numerical aperture at the object 0.01.
- Fields, object height in mm as (x, y): (0, 0), (0, 18.59), (0, 26.02), (0, 37.18).
- Wavelengths: 0.58756, 0.65627, 0.48613 um. The main one is 0.58756 um.
- Image: surface 6, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.3500 | 1.51633 / 64.15 |  |
| 2 | sphere | 0.8824 | 0.8722 | air |  |
| 3 | sphere | infinity | 0.1000 | air | stop |
| 4 | sphere | infinity | 2.4666 | gradient 1 |  |
| 5 | sphere | -1.6539 | 2.0469 | air |  |
| 6 | sphere | infinity |  |  | image |

Materials are index / Abbe number. For `gradient` see the next table.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.58756 | 1.70000 | -0.82964e-1 | 0.16995e-1 |
| 1 | 0.65627 | 1.69475 | -0.84814e-1 | 0.17477e-1 |
| 1 | 0.48613 | 1.71225 | -0.78645e-1 | 0.15871e-1 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.04 | mm | 0.005 | printed | head of the table |
| h | image height | object height 37.18 | -1.1 | mm | 0.022 | printed | head of the table |

## Printed but not compared

- Plots of the aberrations: see the PDF.
- The numbers 1/V10, 1/V00 and so on behind the table. See [text.md](../text.md).

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. The spots are 0.0000 mm RMS on the axis and 0.003 mm or less over the field.
- The patent does not print the distance to the image. The last thickness is the calculated paraxial
  focus.
- The object height 37.18 is calculated: from it, the ray at half of the printed 140.5 deg goes
  through the middle of the stop.
