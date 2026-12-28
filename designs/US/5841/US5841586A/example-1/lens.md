# Single gradient-index lens, 200 mm, f/2.8

- lens: US5841586A/example-1
- source: US5841586A
- example: embodiment 1
- type: gradient-index lens
- elements: 1
- surfaces: sphere
- materials: gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 200
- f_number: 2.8
- wavelength_um: 0.58756, 0.65627, 0.48613, 0.43584
- reading: AI

## Description

A single thick lens with a concave front. By Olympus, from the patent "Optical system", which uses
lenses whose index changes with the distance from the axis against color errors.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- Index and Abbe number are at the d line (587.6 nm).
- Gradient index: n(r) = N0 + N1 r² + N2 r⁴ + N3 r⁶ in the material, where r is the distance from
  the axis in mm. The index does not change along z. The table of the gradients gives the numbers
  for four wavelengths.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 71.43.
- Fields, field angle in deg as (x, y): (0, 0).
- Wavelengths: 0.58756, 0.65627, 0.48613, 0.43584 um. The main one is 0.58756 um.
- Image: surface 4, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 1.0000 | air | stop |
| 2 | sphere | -539.3855 | 30.0000 | gradient 1 |  |
| 3 | sphere | -435.1991 | 196.1227 | air |  |
| 4 | sphere | infinity |  |  | image |

Materials are index / Abbe number. For `gradient` see the next table.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.58756 | 1.70000 | -7.8900e-5 | 5.4463e-10 |
| 1 | 0.65627 | 1.69533 | -7.8922e-5 | 5.4521e-10 |
| 1 | 0.48613 | 1.71089 | -7.8845e-5 | 5.4647e-10 |
| 1 | 0.43584 | 1.71972 | -7.8796e-5 | 5.4187e-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 200 | mm | 0.8 | printed | head of the table |
| bf | paraxial focus from the last surface with glass |  | 196.1227 | mm | 0.8 | printed | last distance of the table |

## Printed but not compared

- Plots of the aberrations: see the PDF.
- The numbers 1/V1, v_eFC and so on behind the gradient tables, which rate the color correction. See
  [text.md](../text.md).

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. On the axis the light meets in a spot of 0.002 mm RMS.
