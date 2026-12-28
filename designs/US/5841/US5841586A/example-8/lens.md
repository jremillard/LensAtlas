# Endoscope objective with a gradient-index lens, 0.65 mm, f/4.25

- lens: US5841586A/example-8
- source: US5841586A
- example: embodiment 8
- type: endoscope objective
- elements: 4
- surfaces: sphere
- materials: gradient index, model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.65
- f_number: 4.25
- half_field_deg: 56.5
- wavelength_um: 0.58756, 0.65627, 0.48613, 0.43584
- reading: AI

## Description

A gradient-index plate in front of the stop and a lens behind it. By Olympus, from the patent
"Optical system", which uses lenses whose index changes with the distance from the axis against
color errors.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- Index and Abbe number are at the d line (587.6 nm).
- Gradient index: n(r) = N0 + N1 r² + N2 r⁴ + N3 r⁶ in the material, where r is the distance from
  the axis in mm. The index does not change along z. The table of the gradients gives the numbers
  for four wavelengths.

## System

- Object at a distance of 9 from surface 1.
- Stop: surface 4.
- Numerical aperture at the object 0.00809.
- Fields, object height in mm as (x, y): (0, 0), (0, 9.933), (0, 14.19).
- Wavelengths: 0.58756, 0.65627, 0.48613, 0.43584 um. The main one is 0.58756 um.
- Image: surface 9, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.3200 | 1.51633 / 64.15 |  |
| 2 | sphere | 0.4397 | 0.1672 | air |  |
| 3 | sphere | infinity | 0.7894 | gradient 1 |  |
| 4 | sphere | infinity | 0.2910 | air | stop |
| 5 | sphere | 2.1800 | 0.5912 | 1.88300 / 40.78 |  |
| 6 | sphere | -1.2158 | 0.3800 | air |  |
| 7 | sphere | infinity | 0.7500 | 1.53172 / 48.91 |  |
| 8 | sphere | infinity | 0.0060 | air |  |
| 9 | sphere | infinity |  |  | image |

Materials are index / Abbe number. For `gradient` see the next table.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.58756 | 1.65200 | -5.4253e-1 | 6.6408e-1 | 1.0097 |
| 1 | 0.65627 | 1.64616 | -5.3145e-1 | 6.5052e-1 | 9.8907e-1 |
| 1 | 0.48613 | 1.66562 | -5.6836e-1 | 6.9570e-1 | 1.0578 |
| 1 | 0.43584 | 1.67733 | -5.9247e-1 | 7.2632e-1 | 1.1002 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.65 | mm | 0.005 | printed | head of the table |
| bf | paraxial focus from the last surface with glass, for the object at its distance |  | 0.0060 | mm | 0.0026 | printed | last distance of the table |

## Printed but not compared

- Plots of the aberrations: see the PDF.
- The numbers 1/V1, v_eFC and so on behind the gradient tables, which rate the color correction. See
  [text.md](../text.md).

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. The spots are 0.0011 mm RMS on the axis and 0.0077 mm at 0.7 of the field, and 0.0108 mm
  at its edge. The picture is 1.14 mm wide.
- The object heights are calculated: from the largest one, the ray at half of the printed field
  angle goes through the middle of the stop. The numerical aperture is calculated from the printed
  F-number.
