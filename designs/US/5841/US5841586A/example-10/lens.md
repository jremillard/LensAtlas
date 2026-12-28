# Small camera lens with a gradient-index lens, 3.5 mm, f/2.8

- lens: US5841586A/example-10
- source: US5841586A
- example: embodiment 10
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.5
- f_number: 2.8
- half_field_deg: 26.75
- wavelength_um: 0.58756, 0.65627, 0.48613, 0.43584
- reading: AI

## Description

A small video camera lens: a flat gradient-index plate and a plastic asphere. By Olympus, from the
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
- Entrance pupil diameter 1.25.
- Fields, field angle in deg as (x, y): (0, 0), (0, 18.72), (0, 26.75).
- Wavelengths: 0.58756, 0.65627, 0.48613, 0.43584 um. The main one is 0.58756 um.
- Image: surface 8, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.9995 | gradient 1 |  |
| 2 | sphere | infinity | 2.4180 | air |  |
| 3 | sphere | infinity | 1.9120 | air | stop |
| 4 | even asphere | 5.7262 | 2.1687 | 1.49241 / 57.66 |  |
| 5 | even asphere | -2.0588 | 1.1430 | air |  |
| 6 | sphere | infinity | 0.7500 | 1.48749 / 70.21 |  |
| 7 | sphere | infinity | 1.1699 | air |  |
| 8 | sphere | infinity |  |  | image |

Materials are index / Abbe number. For `gradient` see the next table.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.58756 | 1.60000 | -6.1989e-3 | -1.0393e-3 |
| 1 | 0.65627 | 1.59400 | -5.9922e-3 | -1.0046e-3 |
| 1 | 0.48613 | 1.61400 | -6.6810e-3 | -1.1201e-3 |
| 1 | 0.43584 | 1.62646 | -7.1807e-3 | -1.2024e-3 |

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | -4.0591e-2 | 1.7649e-2 | -2.9442e-3 |
| 5 | 0 | 1.2889e-2 | -3.2348e-3 | 2.0091e-3 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.5 | mm | 0.05 | printed | head of the table |
| bf | paraxial focus from the last surface with glass |  | 1.1699 | mm | 0.014 | printed | last distance of the table |

## Printed but not compared

- Plots of the aberrations: see the PDF.
- The numbers 1/V1, v_eFC and so on behind the gradient tables, which rate the color correction. See
  [text.md](../text.md).

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. The spots are 0.005 mm RMS on the axis and 0.016 mm at 0.7 of the field.
