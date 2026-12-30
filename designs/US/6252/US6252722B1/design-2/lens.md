# Endoscope objective, plano-convex lens and rod with gradient index, half field 63.4 degrees

- lens: US6252722B1/design-2
- source: US6252722B1
- example: Design No. 2, in text.md
- type: endoscope objective
- elements: 2
- surfaces: sphere
- materials: gradient index, model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.758
- half_field_deg: 63.4
- object_field_mm: 40.0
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
- Field: object heights up to 40.
- Image: surface 4, plane. It is the end of the fiber bundle.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.721 | 1.9 | plano-convex lens, stop on its flat front |
| 2 | -0.8 | 0 | air | touches the next lens |
| 3 | infinity | 1.2 | gradient 1 | lens with gradient index |
| 4 | infinity | 0 | air | end face, joined to the fiber bundle |

Materials are index / Abbe number. For `gradient` see the next table.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 | N4 | N5 | N6 | N7 | N8 | N9 | N10 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.5876 | 1.8 | -0.1354896 | -0.08668787 | -0.006525169 | -0.002578603 | -0.0005083483 | -0.0001742769 | -4.694787e-05 | -1.561683e-05 | -4.796525e-06 | -1.604785e-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.758 | mm | 0.00152 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are in units of the radius of the gradient-index lens, taken as 1 mm here.
- The image plane is the end face of the gradient-index lens. The patent says that it is placed for
  the best picture over the whole field, not at the paraxial focus, which lies 0.158 behind it.
- The patent prints the index as n(r)² = 1.8² (1 - (g r)² + h4 (g r)⁴), with g = 0.388, h4 = -4. The
  table has the same function as a power series of n. It agrees within 0.000001 up to r = 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
