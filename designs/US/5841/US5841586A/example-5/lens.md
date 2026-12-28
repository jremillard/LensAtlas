# Endoscope objective with a gradient-index lens, 0.59 mm, f/3.4

- lens: US5841586A/example-5
- source: US5841586A
- example: embodiment 5
- type: endoscope objective
- elements: 3
- surfaces: sphere
- materials: gradient index, model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.59
- f_number: 3.4
- half_field_deg: 56.6
- wavelength_um: 0.58756, 0.65627, 0.48613, 0.43584
- reading: AI

## Description

A front lens close to the stop, a gradient-index lens right behind it and a cover glass. By Olympus,
from the patent "Optical system", which uses lenses whose index changes with the distance from the
axis against color errors.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- Index and Abbe number are at the d line (587.6 nm).
- Gradient index: n(r) = N0 + N1 r² + N2 r⁴ + N3 r⁶ in the material, where r is the distance from
  the axis in mm. The index does not change along z. The table of the gradients gives the numbers
  for four wavelengths.

## System

- Object at a distance of 9 from surface 1.
- Stop: surface 3.
- Numerical aperture at the object 0.00924.
- Fields, object height in mm as (x, y): (0, 0), (0, 9.926), (0, 14.18).
- Wavelengths: 0.58756, 0.65627, 0.48613, 0.43584 um. The main one is 0.58756 um.
- Image: surface 8, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.3200 | 1.48749 / 70.21 |  |
| 2 | sphere | 0.7618 | 0.3792 | air |  |
| 3 | sphere | infinity | 0.0300 | air | stop |
| 4 | sphere | infinity | 0.8916 | gradient 1 |  |
| 5 | sphere | -0.6460 | 0.3569 | air |  |
| 6 | sphere | infinity | 0.7600 | 1.51633 / 64.15 |  |
| 7 | sphere | infinity | -0.0075 | air |  |
| 8 | sphere | infinity |  |  | image |

Materials are index / Abbe number. For `gradient` see the next table.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.58756 | 1.69680 | -3.5000e-1 | 3.5660e-1 | 1.4540 |
| 1 | 0.65627 | 1.69297 | -3.5583e-1 | 3.6254e-1 | 1.4782 |
| 1 | 0.48613 | 1.70552 | -3.3639e-1 | 3.4273e-1 | 1.3975 |
| 1 | 0.43584 | 1.71234 | -3.4033e-1 | 7.9916e-1 | -1.3650 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.59 | mm | 0.005 | printed | head of the table |
| bf | paraxial focus from the last surface with glass, for the object at its distance |  | -0.0075 | mm | 0.0024 | printed | last distance of the table |

## Printed but not compared

- Plots of the aberrations: see the PDF.
- The numbers 1/V1, v_eFC and so on behind the gradient tables, which rate the color correction. See
  [text.md](../text.md).

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. The spots are 0.0013 mm RMS on the axis and 0.0030 mm at 0.7 of the field, and 0.0038 mm
  at its edge. The picture is 1.06 mm wide. Two misprints are corrected here. The second distance is
  printed as 9.3792. With 0.3792 the focal length comes out as printed, 0.59. The last distance is
  printed as 0.0075. The focus comes out 0.0074 in front of the last surface, so the minus sign is
  missing.
- The object heights are calculated: from the largest one, the ray at half of the printed field
  angle goes through the middle of the stop. The numerical aperture is calculated from the printed
  F-number.
