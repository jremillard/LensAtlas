# Rod with gradient index as an endoscope objective, half field 38.7 degrees

- lens: US6252722B1/comparative-example
- source: US6252722B1
- example: Comparative example, in text.md
- type: endoscope objective
- elements: 1
- surfaces: sphere
- materials: gradient index
- configurations: 1
- object: finite
- focal_length_mm: 1.525
- half_field_deg: 38.7
- object_field_mm: 16.0
- wavelength_um: 0.5876
- reading: AI

## Description

A plain rod whose index falls from the axis to the edge, used as an objective in front of a fiber
bundle. The patent shows it to compare its own lenses with: its angle of view is much smaller.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The text gives no wavelength for the index.
- Gradient index: n(r) = N0 + N1 r² + N2 r⁴ + … in the material, where r is the distance from the
  axis. The index does not change along z.

## System

- Object at a distance of 20 from surface 1.
- Stop: surface 1.
- Aperture: 0.8 mm diameter at the stop.
- Field: object heights up to 16.
- Image: surface 2, plane. It is the end of the fiber bundle.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 4 | gradient 1 | lens with gradient index |
| 2 | infinity | 0 | air | end face, joined to the fiber bundle |

Materials are index / Abbe number. For `gradient` see the next table.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 | N4 |
|---|---|---|---|---|---|---|
| 1 | 0.5876 | 1.64 | -0.1312 | 0.004471296 | 0.0003577037 | 2.252102e-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.525 | mm | 0.00305 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are in units of the radius of the gradient-index lens, taken as 1 mm here.
- The image plane is the end face of the gradient-index lens. The patent says that it is placed for
  the best picture over the whole field, not at the paraxial focus, which lies 0.071 behind it.
- The patent prints the index as n(r)² = 1.64² (1 - (g r)² + h4 (g r)⁴), with g = 0.4, h4 = 0.463.
  The table has the same function as a power series of n. It agrees within 0.000001 up to r = 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
