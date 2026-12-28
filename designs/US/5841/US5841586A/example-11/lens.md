# Endoscope objective with a gradient-index lens, 0.96 mm, f/4.25

- lens: US5841586A/example-11
- source: US5841586A
- example: embodiment 11
- type: endoscope objective
- elements: 3
- surfaces: sphere
- materials: gradient index, model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.96
- f_number: 4.25
- half_field_deg: 56.45
- wavelength_um: 0.58756, 0.65627, 0.48613, 0.43584
- reading: AI

## Description

A single gradient-index lens between a front window and a cover glass. By Olympus, from the patent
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
- Numerical aperture at the object 0.0117.
- Fields, object height in mm as (x, y): (0, 0), (0, 10.06), (0, 14.37).
- Wavelengths: 0.58756, 0.65627, 0.48613, 0.43584 um. The main one is 0.58756 um.
- Image: surface 8, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.3000 | 1.51633 / 64.15 |  |
| 2 | sphere | infinity | 0.1500 | air |  |
| 3 | sphere | -1.7433 | 0.9471 | gradient 1 |  |
| 4 | sphere | infinity | 1.4220 | gradient 1 | stop, inside the lens |
| 5 | sphere | -0.9326 | 0.3800 | air | surface 4 in the patent |
| 6 | sphere | infinity | 0.7500 | 1.53172 / 48.91 | surface 5 in the patent |
| 7 | sphere | infinity | 0.0023 | air | surface 6 in the patent |
| 8 | sphere | infinity |  |  | image |

Materials are index / Abbe number. For `gradient` see the next table.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.58756 | 1.57000 | -1.8143e-1 | 9.8792e-2 | -1.8066e-1 |
| 1 | 0.65627 | 1.56715 | -1.7983e-1 | 9.7920e-2 | -1.7907e-1 |
| 1 | 0.48613 | 1.57665 | -1.8517e-1 | 1.0083e-1 | -1.8438e-1 |
| 1 | 0.43584 | 1.58176 | -1.8795e-1 | 1.0115e-1 | -1.8621e-1 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.96 | mm | 0.005 | printed | head of the table |
| bf | paraxial focus from the last surface with glass, for the object at its distance |  | 0.0023 | mm | 0.0038 | printed | last distance of the table |

## Printed but not compared

- Plots of the aberrations: see the PDF.
- The numbers 1/V1, v_eFC and so on behind the gradient tables, which rate the color correction. See
  [text.md](../text.md).

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. The spots are 0.0002 mm RMS on the axis and 0.0043 mm at 0.7 of the field, and 0.0050 mm
  at its edge. The picture is 1.60 mm wide. The stop lies inside the lens, 0.9471 mm behind its
  first surface, says the text. So the lens is split there into two rows of the same material,
  0.9471 + 1.4220 = 2.3691. The gradient goes on unchanged across the split.
- The object heights are calculated: from the largest one, the ray at half of the printed field
  angle goes through the middle of the stop. The numerical aperture is calculated from the printed
  F-number.
