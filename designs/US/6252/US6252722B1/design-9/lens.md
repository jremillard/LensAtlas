# Endoscope objective, plano-convex lens and rod with gradient index, half field 68.2 degrees

- lens: US6252722B1/design-9
- source: US6252722B1
- example: Design No. 9, in text.md
- type: endoscope objective
- elements: 2
- surfaces: sphere
- materials: gradient index, model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.018
- half_field_deg: 68.2
- object_field_mm: 50.0
- wavelength_um: 0.5876
- reading: AI

## Description

A very thin objective for the tip of an endoscope, by Nippon Sheet Glass. A small plano-convex lens
in front of a rod with gradient index widens the angle of view. The fiber bundle sits on the end of
the rod.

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
- Field: object heights up to 50.
- Image: surface 4, plane. It is the end of the fiber bundle.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.887 | 1.9091 | plano-convex lens, stop on its flat front |
| 2 | -1.449 | 0 | air | touches the next lens |
| 3 | infinity | 2.006 | gradient 1 | lens with gradient index |
| 4 | infinity | 0 | air | end face, joined to the fiber bundle |

Materials are index / Abbe number. For `gradient` see the next table.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 | N4 | N5 | N6 | N7 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.5876 | 1.9 | -0.152 | -0.02293376 | -0.001834701 | -0.0002851859 | -4.496044e-05 | -7.924966e-06 | -1.452072e-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.018 | mm | 0.00204 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are in units of the radius of the gradient-index lens, taken as 1 mm here.
- The image plane is the end face of the gradient-index lens. The patent says that it is placed for
  the best picture over the whole field, not at the paraxial focus, which lies 0.156 behind it.
- The patent prints the index as n(r)² = 1.9² (1 - (g r)² + h4 (g r)⁴), with g = 0.4, h4 = -0.693.
  The table has the same function as a power series of n. It agrees within 0.000001 up to r = 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
