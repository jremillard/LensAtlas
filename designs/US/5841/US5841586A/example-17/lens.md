# Small camera lens with a gradient-index lens and a diffractive surface, 3.1 mm, f/2.8

- lens: US5841586A/example-17
- source: US5841586A
- example: embodiment 17
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere, diffractive
- materials: gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.1
- f_number: 2.8
- half_field_deg: 32.7
- wavelength_um: 0.58756, 0.65627, 0.48613, 0.43584
- reading: AI

## Description

A small video camera lens: one gradient-index lens, and a diffractive surface on the glass in front
of the sensor. By Olympus, from the patent "Optical system", which uses lenses whose index changes
with the distance from the axis against color errors.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- Index and Abbe number are at the d line (587.6 nm).
- Gradient index: n(r) = N0 + N1 r² + N2 r⁴ + N3 r⁶ in the material, where r is the distance from
  the axis in mm. The index does not change along z. The table of the gradients gives the numbers
  for four wavelengths.
- Conic and asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and
  r is the distance from the axis. K = 0 is a sphere.
- The diffractive surface is written the way of the patent: as a very thin layer of index 1000
  (Sweatt model). So a package needs no grating for it. The index of the layer is 1 + 999 times the
  wavelength over 587.56 nm.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 1.107.
- Fields, field angle in deg as (x, y): (0, 0), (0, 22.89), (0, 32.7).
- Wavelengths: 0.58756, 0.65627, 0.48613, 0.43584 um. The main one is 0.58756 um.
- Image: surface 8, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.1000 | air | stop |
| 2 | sphere | infinity | 4.6740 | gradient 1 |  |
| 3 | sphere | -3.7203 | 1.9817 | air |  |
| 4 | even asphere | 7000.0000 | 0.0010 | 1000 / -3.45 | diffractive layer |
| 5 | sphere | infinity | 0.5000 | 1.45851 / 66.75 |  |
| 6 | sphere | infinity | 0.7500 | 1.53172 / 48.91 |  |
| 7 | sphere | infinity | 0.0032 | air |  |
| 8 | sphere | infinity |  |  | image |

Materials are index / Abbe number. For `gradient` see the next table.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.58756 | 1.70000 | -1.4314e-2 | -7.4587e-4 | 3.4977e-4 |
| 1 | 0.65627 | 1.69580 | -1.4176e-2 | -7.4587e-4 | 3.4977e-4 |
| 1 | 0.48613 | 1.70980 | -1.4636e-2 | -7.4587e-4 | 3.4977e-4 |
| 1 | 0.43584 | 1.71757 | -1.4899e-2 | -7.4587e-4 | 3.4977e-4 |

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -2.1097e-5 | 5.0147e-6 | -3.0443e-7 | -1.3365e-8 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.1 | mm | 0.05 | printed | head of the table |
| bf | paraxial focus from the last surface with glass |  | 0.0032 | mm | 0.012 | printed | last distance of the table |

## Printed but not compared

- Plots of the aberrations: see the PDF.
- The numbers 1/V1, v_eFC and so on behind the gradient tables, which rate the color correction. See
  [text.md](../text.md).

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. The spots are 0.008 to 0.02 mm RMS over the field.
