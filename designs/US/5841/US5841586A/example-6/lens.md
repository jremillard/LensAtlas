# Relay lens with two gradient-index plates, 1:1, NA 0.073

- lens: US5841586A/example-6
- source: US5841586A
- example: embodiment 6
- type: microscope relay lens
- elements: 4
- surfaces: sphere
- materials: gradient index, model glass
- configurations: 1
- object: finite
- magnification: 1
- numerical_aperture: 0.073
- object_field_mm: 0.98
- wavelength_um: 0.58756, 0.65627, 0.48613, 0.43584
- reading: AI

## Description

A relay of 1:1 for a rigid endoscope: two glass rods, and a flat gradient-index plate on each side
of the middle. By Olympus, from the patent "Optical system", which uses lenses whose index changes
with the distance from the axis against color errors.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- Index and Abbe number are at the d line (587.6 nm).
- Gradient index: n(r) = N0 + N1 r² + N2 r⁴ + N3 r⁶ in the material, where r is the distance from
  the axis in mm. The index does not change along z. The table of the gradients gives the numbers
  for four wavelengths.

## System

- Object at a distance of 4.9 from surface 1.
- Stop: surface 3.
- Numerical aperture at the object 0.073.
- Fields, object height in mm as (x, y): (0, 0), (0, 0.686), (0, 0.98).
- Wavelengths: 0.58756, 0.65627, 0.48613, 0.43584 um. The main one is 0.58756 um.
- Image: surface 7, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 10.2360 | 21.3300 | 1.62004 / 36.26 |  |
| 2 | sphere | infinity | 3.2080 | gradient 1 |  |
| 3 | sphere | infinity | 1.6240 | air | stop, placed by us |
| 4 | sphere | infinity | 3.2080 | gradient 1 |  |
| 5 | sphere | infinity | 21.3300 | 1.62004 / 36.26 |  |
| 6 | sphere | -10.2360 | 4.8999 | air |  |
| 7 | sphere | infinity |  |  | image |

Materials are index / Abbe number. For `gradient` see the next table.

| gradient | wavelength (um) | N0 | N1 |
|---|---|---|---|
| 1 | 0.58756 | 1.66400 | -7.5000e-3 |
| 1 | 0.65627 | 1.65879 | -7.4966e-3 |
| 1 | 0.48613 | 1.67617 | -7.5080e-3 |
| 1 | 0.43584 | 1.68636 | -7.4906e-3 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface with glass, for the object at its distance |  | 4.8999 | mm | 0.02 | printed | last distance of the table |
| m | magnification |  | -1 |  | 0.004 | printed | head of the table |

## Printed but not compared

- Plots of the aberrations: see the PDF.
- The numbers 1/V1, v_eFC and so on behind the gradient tables, which rate the color correction. See
  [text.md](../text.md).

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. The spots are 0.0021 mm RMS on the axis and 0.0057 mm at 0.7 of the field, and 0.0096 mm
  at its edge. The picture is 1.96 mm wide. The patent marks no stop. Here it is in the middle, at
  the back of the first plate. Both plates have the same gradient.
