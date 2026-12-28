# Endoscope objective with a gradient-index lens, 2 elements, 1.48 mm, with filters

- lens: US6519098B2/example-11
- source: US6519098B2
- example: embodiment 11
- type: endoscope objective
- elements: 7
- surfaces: sphere
- materials: gradient index, model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.48
- numerical_aperture: 0.0082
- half_field_deg: 70.15
- wavelength_um: 0.58756, 0.65627, 0.48613
- reading: AI

## Description

A tiny wide-angle objective for the tip of an endoscope. It sees 140.3 degrees with two lenses,
because the index of one of them changes with the distance from the axis. By Olympus, from the
patent "Objective lens system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- Index and Abbe number are at the d line (587.6 nm).
- Gradient index: n(r) = N0 + N1 r² + N2 r⁴ + N3 r⁶ in the material, where r is the distance from
  the axis in mm. The index does not change along z.

## System

- Object at a distance of 11.6 from surface 1.
- Stop: surface 3.
- Numerical aperture at the object 0.0082.
- Fields, object height in mm as (x, y): (0, 0), (0, 16.65), (0, 23.31), (0, 33.30).
- Wavelengths: 0.58756, 0.65627, 0.48613 um. The main one is 0.58756 um.
- Image: surface 15, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.3999 | 1.65160 / 58.52 |  |
| 2 | sphere | 1.3620 | 1.2404 | air |  |
| 3 | sphere | infinity | 0.4587 | air | stop |
| 4 | sphere | 27.7558 | 3.0744 | gradient 1 |  |
| 5 | sphere | -2.1899 | 0.5724 | air |  |
| 6 | sphere | infinity | 0.4000 | 1.51633 / 64.15 |  |
| 7 | sphere | infinity | 0.0300 | air |  |
| 8 | sphere | infinity | 0.6200 | 1.52000 / 74.00 |  |
| 9 | sphere | infinity | 0.0300 | air |  |
| 10 | sphere | infinity | 0.4000 | 1.51633 / 64.15 |  |
| 11 | sphere | infinity | 0.4800 | air |  |
| 12 | sphere | infinity | 1.1000 | 1.51633 / 64.15 |  |
| 13 | sphere | infinity | 1.0000 | 1.51633 / 64.15 |  |
| 14 | sphere | infinity | 0 | air |  |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number. For `gradient` see the next table.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.58756 | 1.63300 | -0.37202e-1 | 0.26687e-2 | 0.94109e-3 |
| 1 | 0.65627 | 1.62841 | -0.37680e-1 | 0.21318e-2 | 0.11022e-2 |
| 1 | 0.48613 | 1.64370 | -0.36087e-1 | 0.39213e-2 | 0.56515e-3 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.48 | mm | 0.0059 | printed | head of the table |
| h | image height | object height 33.30 | -1.54 | mm | 0.031 | printed | head of the table |
| bf | paraxial focus from the last glass, for the object at its distance |  | 0 | mm | 0.03 | printed | the table ends with this surface, so the image is on it. The tolerance is one depth of focus |

## Printed but not compared

- Plots of the aberrations: see the PDF.
- The numbers 1/V10, 1/V00 and so on behind the table. See [text.md](../text.md).

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. The spots are 0.0002 mm RMS on the axis and 0.001 mm or less over the field.
- The object height 33.30 is calculated: from it, the ray at half of the printed 140.3 deg goes
  through the middle of the stop.
