# Endoscope objective with a gradient-index lens, 3 elements, 0.96 mm

- lens: US6519098B2/example-18
- source: US6519098B2
- example: embodiment 18
- type: endoscope objective
- elements: 3
- surfaces: sphere
- materials: gradient index, model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.96
- numerical_aperture: 0.01
- half_field_deg: 54.25
- wavelength_um: 0.58756, 0.65627, 0.48613
- reading: AI

## Description

A tiny wide-angle objective for the tip of an endoscope. It sees 108.5 degrees with 3 lenses,
because the index of one of them changes with the distance from the axis. By Olympus, from the
patent "Objective lens system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- Index and Abbe number are at the d line (587.6 nm).
- Gradient index: n(r) = N0 + N1 r² + N2 r⁴ + N3 r⁶ in the material, where r is the distance from
  the axis in mm. The index does not change along z.

## System

- Object at a distance of 10 from surface 1.
- Stop: surface 4.
- Numerical aperture at the object 0.01.
- Fields, object height in mm as (x, y): (0, 0), (0, 6.50), (0, 9.10), (0, 13.00).
- Wavelengths: 0.58756, 0.65627, 0.48613 um. The main one is 0.58756 um.
- Image: surface 7, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.3500 | 1.77250 / 49.60 |  |
| 2 | sphere | 1.3385 | 0.3000 | air |  |
| 3 | sphere | infinity | 2.0000 | 1.51633 / 64.15 |  |
| 4 | sphere | infinity | 0.0500 | air | stop |
| 5 | sphere | infinity | 2.3091 | gradient 1 |  |
| 6 | sphere | -1.4778 | 2.4882 | air |  |
| 7 | sphere | infinity |  |  | image |

Materials are index / Abbe number. For `gradient` see the next table.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.58756 | 1.75000 | -0.33160e-1 | 0.27722e-1 |
| 1 | 0.65627 | 1.74500 | -0.33359e-1 | 0.27888e-1 |
| 1 | 0.48613 | 1.76167 | -0.32696e-1 | 0.27334e-1 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.96 | mm | 0.005 | printed | head of the table |

## Printed but not compared

- Plots of the aberrations: see the PDF.
- Image height: 0.85 mm.
- The numbers 1/V10, 1/V00 and so on behind the table. See [text.md](../text.md).

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. The spots are 0.0011 mm RMS on the axis and 0.002 mm or less over the field.
- The patent does not print the distance to the image. The last thickness is the calculated paraxial
  focus.
- The object height 13.00 is calculated from the printed field angle of 108.5 deg. The image is then
  0.80 mm high. Printed is 0.85, so the patent may count the angle differently, and this value is
  not compared.
