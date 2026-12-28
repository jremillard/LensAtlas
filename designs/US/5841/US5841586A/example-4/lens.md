# Endoscope objective with a gradient-index lens, 0.77 mm, f/4.7

- lens: US5841586A/example-4
- source: US5841586A
- example: embodiment 4
- type: endoscope objective
- elements: 4
- surfaces: sphere
- materials: gradient index, model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.77
- f_number: 4.7
- half_field_deg: 56.65
- wavelength_um: 0.58756, 0.65627, 0.48613, 0.43584
- reading: AI

## Description

Four elements. The gradient-index lens behind the stop does most of the work. By Olympus, from the
patent "Optical system", which uses lenses whose index changes with the distance from the axis
against color errors.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- Index and Abbe number are at the d line (587.6 nm).
- Gradient index: n(r) = N0 + N1 r² + N2 r⁴ + N3 r⁶ in the material, where r is the distance from
  the axis in mm. The index does not change along z. The table of the gradients gives the numbers
  for four wavelengths.

## System

- Object at a distance of 9 from surface 1.
- Stop: surface 5.
- Numerical aperture at the object 0.00875.
- Fields, object height in mm as (x, y): (0, 0), (0, 9.982), (0, 14.26).
- Wavelengths: 0.58756, 0.65627, 0.48613, 0.43584 um. The main one is 0.58756 um.
- Image: surface 10, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.3200 | 1.51633 / 64.15 |  |
| 2 | sphere | 0.4025 | 0.2229 | air |  |
| 3 | sphere | infinity | 0.6556 | 1.84666 / 23.78 |  |
| 4 | sphere | -0.9538 | 0.1230 | air |  |
| 5 | sphere | infinity | 0.6316 | air | stop |
| 6 | sphere | 2.1852 | 0.8955 | gradient 1 |  |
| 7 | sphere | -3.2816 | 0.3800 | air |  |
| 8 | sphere | infinity | 0.7500 | 1.53172 / 48.91 |  |
| 9 | sphere | infinity | 0.0048 | air |  |
| 10 | sphere | infinity |  |  | image |

Materials are index / Abbe number. For `gradient` see the next table.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.58756 | 1.65000 | -1.5405e-1 | 1.5784e-1 | 2.9179e-2 |
| 1 | 0.65627 | 1.64512 | -1.5400e-1 | 1.5784e-1 | 2.9179e-2 |
| 1 | 0.48613 | 1.66138 | -1.5418e-1 | 1.5784e-1 | 2.9179e-2 |
| 1 | 0.43584 | 1.67088 | -1.5430e-1 | 1.5784e-1 | 2.9179e-2 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.77 | mm | 0.005 | printed | head of the table |
| bf | paraxial focus from the last surface with glass, for the object at its distance |  | 0.0048 | mm | 0.0031 | printed | last distance of the table |

## Printed but not compared

- Plots of the aberrations: see the PDF.
- The numbers 1/V1, v_eFC and so on behind the gradient tables, which rate the color correction. See
  [text.md](../text.md).

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. The spots are 0.0018 mm RMS on the axis and 0.0033 mm at 0.7 of the field, and 0.0041 mm
  at its edge. The picture is 1.60 mm wide.
- The object heights are calculated: from the largest one, the ray at half of the printed field
  angle goes through the middle of the stop. The numerical aperture is calculated from the printed
  F-number.
- The patent prints the d line as 581.56 nm. It is taken as 587.56 nm, as in the other embodiments.
