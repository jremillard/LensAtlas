# Telephoto lens with a gradient-index lens, 200 mm, f/3.5

- lens: US5841586A/example-3
- source: US5841586A
- example: embodiment 3
- type: telephoto lens
- elements: 3
- surfaces: sphere
- materials: gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 200
- f_number: 3.5
- half_field_deg: 6.15
- wavelength_um: 0.58756, 0.65627, 0.48613, 0.43584
- reading: AI

## Description

A thick gradient-index front lens and two ordinary ones. By Olympus, from the patent "Optical
system", which uses lenses whose index changes with the distance from the axis against color errors.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- Index and Abbe number are at the d line (587.6 nm).
- Gradient index: n(r) = N0 + N1 r² + N2 r⁴ + N3 r⁶ in the material, where r is the distance from
  the axis in mm. The index does not change along z. The table of the gradients gives the numbers
  for four wavelengths.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter 57.14.
- Fields, field angle in deg as (x, y): (0, 0), (0, 4.305), (0, 6.15).
- Wavelengths: 0.58756, 0.65627, 0.48613, 0.43584 um. The main one is 0.58756 um.
- Image: surface 8, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 92.1037 | 23.8235 | gradient 1 |  |
| 2 | sphere | 74.8597 | 5.1710 | air |  |
| 3 | sphere | 45.9880 | 15.6257 | 1.83400 / 37.17 |  |
| 4 | sphere | 36.5604 | 18.9259 | air |  |
| 5 | sphere | infinity | 0.6255 | air | stop |
| 6 | sphere | 218.9472 | 7.4011 | 1.60342 / 38.01 |  |
| 7 | sphere | -725.0040 | 124.6556 | air |  |
| 8 | sphere | infinity |  |  | image |

Materials are index / Abbe number. For `gradient` see the next table.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.58756 | 1.65000 | -8.0403e-5 | -1.5195e-9 |
| 1 | 0.65627 | 1.64512 | -8.0826e-5 | -1.5479e-9 |
| 1 | 0.48613 | 1.66138 | -7.9385e-5 | -1.4948e-9 |
| 1 | 0.43584 | 1.67083 | -7.8549e-5 | -1.4037e-9 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 200 | mm | 0.8 | printed | head of the table |
| bf | paraxial focus from the last surface with glass |  | 124.6556 | mm | 0.8 | printed | last distance of the table |

## Printed but not compared

- Plots of the aberrations: see the PDF.
- The numbers 1/V1, v_eFC and so on behind the gradient tables, which rate the color correction. See
  [text.md](../text.md).

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. The spots are 0.003 to 0.008 mm RMS over the field.
