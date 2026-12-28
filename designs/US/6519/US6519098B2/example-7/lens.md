# Endoscope objective with a gradient-index lens, 2 elements, 1.11 mm

- lens: US6519098B2/example-7
- source: US6519098B2
- example: embodiment 7
- type: endoscope objective
- elements: 2
- surfaces: sphere
- materials: gradient index, model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.11
- numerical_aperture: 0.01
- half_field_deg: 52.4
- wavelength_um: 0.58756, 0.65627, 0.48613
- reading: AI

## Description

A tiny wide-angle objective for the tip of an endoscope. It sees 104.8 degrees with two lenses,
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
- Fields, object height in mm as (x, y): (0, 0), (0, 8.33), (0, 11.66), (0, 16.66).
- Wavelengths: 0.58756, 0.65627, 0.48613 um. The main one is 0.58756 um.
- Image: surface 6, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.2945 | gradient 1 |  |
| 2 | sphere | 1.0451 | 0.8845 | air |  |
| 3 | sphere | infinity | 0.1000 | air | stop |
| 4 | sphere | 2.6882 | 2.0134 | 1.88300 / 40.78 |  |
| 5 | sphere | -1.5483 | 2.0533 | air |  |
| 6 | sphere | infinity |  |  | image |

Materials are index / Abbe number. For `gradient` see the next table.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.58756 | 1.51633 | 0.26303 | -0.10874 |
| 1 | 0.65627 | 1.51385 | 0.26382 | -0.10907 |
| 1 | 0.48613 | 1.52190 | 0.26119 | -0.10798 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.11 | mm | 0.005 | printed | head of the table |

## Printed but not compared

- Plots of the aberrations: see the PDF.
- Image height: 0.85 mm.
- The numbers 1/V10, 1/V00 and so on behind the table. See [text.md](../text.md).

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. The spots are 0.0065 mm RMS on the axis and 0.046 mm or less over the field.
- The patent does not print the distance to the image. The last thickness is the calculated paraxial
  focus.
- The object height 16.66 is calculated from the printed field angle of 104.8 deg. The image is then
  0.81 mm high. Printed is 0.85, so the patent may count the angle differently, and this value is
  not compared.
