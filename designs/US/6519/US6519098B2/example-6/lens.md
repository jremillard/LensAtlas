# Endoscope objective with a gradient-index lens, 2 elements, 1.37 mm

- lens: US6519098B2/example-6
- source: US6519098B2
- example: embodiment 6
- type: endoscope objective
- elements: 2
- surfaces: sphere
- materials: gradient index, model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.37
- numerical_aperture: 0.01
- half_field_deg: 46.65
- wavelength_um: 0.58756, 0.65627, 0.48613
- reading: AI

## Description

A tiny wide-angle objective for the tip of an endoscope. It sees 93.3 degrees with two lenses,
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
- Fields, object height in mm as (x, y): (0, 0), (0, 5.36), (0, 7.51), (0, 10.72).
- Wavelengths: 0.58756, 0.65627, 0.48613 um. The main one is 0.58756 um.
- Image: surface 6, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 1.5026 | gradient 1 |  |
| 2 | sphere | 2.5886 | 0.8187 | air |  |
| 3 | sphere | infinity | 0.1000 | air | stop |
| 4 | sphere | 3.7062 | 2.1446 | 1.88300 / 40.78 |  |
| 5 | sphere | -1.5967 | 1.9477 | air |  |
| 6 | sphere | infinity |  |  | image |

Materials are index / Abbe number. For `gradient` see the next table.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.58756 | 1.65000 | 0.21000e-1 | 0.20240e-1 | 0.14372e-1 |
| 1 | 0.65627 | 1.64443 | 0.21630e-1 | 0.20847e-1 | 0.14803e-1 |
| 1 | 0.48613 | 1.66300 | 0.19530e-1 | 0.18823e-1 | 0.13366e-1 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.37 | mm | 0.0055 | printed | head of the table |

## Printed but not compared

- Plots of the aberrations: see the PDF.
- Image height: 0.85 mm.
- The numbers 1/V10, 1/V00 and so on behind the table. See [text.md](../text.md).

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. The spots are 0.0032 mm RMS on the axis and 0.011 mm or less over the field.
- The patent does not print the distance to the image. The last thickness is the calculated paraxial
  focus.
- The object height 10.72 is calculated from the printed field angle of 93.3 deg. The image is then
  0.73 mm high. Printed is 0.85, so the patent may count the angle differently, and this value is
  not compared.
