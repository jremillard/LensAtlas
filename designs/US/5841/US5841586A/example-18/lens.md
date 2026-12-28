# Small camera lens with a gradient-index lens, 3.4 mm, f/2.5

- lens: US5841586A/example-18
- source: US5841586A
- example: embodiment 18
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.4
- f_number: 2.5
- half_field_deg: 29.9
- wavelength_um: 0.58756, 0.65627, 0.48613, 0.43584
- reading: AI

## Description

A small video camera lens of two elements. The gradient of the front one lowers the power. By
Olympus, from the patent "Optical system", which uses lenses whose index changes with the distance
from the axis against color errors.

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
- Entrance pupil diameter 1.36.
- Fields, field angle in deg as (x, y): (0, 0), (0, 20.93), (0, 29.9).
- Wavelengths: 0.58756, 0.65627, 0.48613, 0.43584 um. The main one is 0.58756 um.
- Image: surface 8, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 2.7792 | 1.9911 | gradient 1 |  |
| 2 | sphere | 2.0705 | 1.8771 | air |  |
| 3 | sphere | infinity | 1.1110 | air | stop |
| 4 | sphere | 13.5558 | 2.8020 | 1.79952 / 42.24 |  |
| 5 | even asphere | -2.3302 | 0.9255 | air |  |
| 6 | sphere | infinity | 0.7500 | 1.48749 / 70.21 |  |
| 7 | sphere | infinity | 1.1676 | air |  |
| 8 | sphere | infinity |  |  | image |

Materials are index / Abbe number. For `gradient` see the next table.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.58756 | 1.50000 | 2.9522e-3 | 8.9433e-4 |
| 1 | 0.65627 | 1.49400 | 3.0407e-3 | 9.2116e-4 |
| 1 | 0.48613 | 1.51400 | 2.7455e-3 | 8.3172e-4 |
| 1 | 0.43584 | 1.52756 | 2.4308e-3 | 7.4093e-4 |

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | 1.6094e-2 | -1.4276e-3 | 6.3419e-4 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.4 | mm | 0.05 | printed | head of the table |
| bf | paraxial focus from the last surface with glass |  | 1.1676 | mm | 0.014 | printed | last distance of the table |

## Printed but not compared

- Plots of the aberrations: see the PDF.
- The numbers 1/V1, v_eFC and so on behind the gradient tables, which rate the color correction. See
  [text.md](../text.md).

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. The spots are 0.012 mm RMS up to 0.7 of the field.
