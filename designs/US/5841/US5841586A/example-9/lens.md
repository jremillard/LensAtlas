# Small camera lens with a gradient-index lens, 2.74 mm, f/2.8

- lens: US5841586A/example-9
- source: US5841586A
- example: embodiment 9
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.74
- f_number: 2.8
- half_field_deg: 34.05
- wavelength_um: 0.58756, 0.65627, 0.48613, 0.43584
- reading: AI

## Description

A small video camera lens of two elements. The front one has the gradient. By Olympus, from the
patent "Optical system", which uses lenses whose index changes with the distance from the axis
against color errors.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- Index and Abbe number are at the d line (587.6 nm).
- Gradient index: n(r) = N0 + N1 r² + N2 r⁴ + N3 r⁶ in the material, where r is the distance from
  the axis in mm. The index does not change along z. The table of the gradients gives the numbers
  for four wavelengths.
- Conic and asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and
  r is the distance from the axis. K = 0 is a sphere.

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter 0.9786.
- Fields, field angle in deg as (x, y): (0, 0), (0, 23.83), (0, 34.05).
- Wavelengths: 0.58756, 0.65627, 0.48613, 0.43584 um. The main one is 0.58756 um.
- Image: surface 8, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 3.0226 | 1.7507 | gradient 1 |  |
| 2 | sphere | 1.4700 | 1.6154 | air |  |
| 3 | sphere | infinity | 1.1572 | air | stop |
| 4 | sphere | 3.7806 | 2.4588 | 1.69680 / 55.53 |  |
| 5 | even asphere | -2.2830 | 0.7143 | air |  |
| 6 | sphere | infinity | 0.7500 | 1.48749 / 70.21 |  |
| 7 | sphere | infinity | 1.1839 | air |  |
| 8 | sphere | infinity |  |  | image |

Materials are index / Abbe number. For `gradient` see the next table.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.58756 | 1.60000 | -8.0063e-3 | -2.4555e-3 |
| 1 | 0.65627 | 1.59400 | -7.7381e-3 | -2.3621e-3 |
| 1 | 0.48613 | 1.61400 | -8.5860e-3 | -2.6962e-3 |
| 1 | 0.43584 | 1.62646 | -8.8951e-3 | -2.9391e-3 |

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | 3.1652e-2 | 5.4023e-5 | 5.2354e-4 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.74 | mm | 0.011 | printed | head of the table |
| bf | paraxial focus from the last surface with glass |  | 1.1839 | mm | 0.011 | printed | last distance of the table |

## Printed but not compared

- Plots of the aberrations: see the PDF.
- The numbers 1/V1, v_eFC and so on behind the gradient tables, which rate the color correction. See
  [text.md](../text.md).

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. The spots are 0.004 mm RMS on the axis and 0.010 mm at 0.7 of the field.
