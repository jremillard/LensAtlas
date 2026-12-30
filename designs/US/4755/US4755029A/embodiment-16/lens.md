# Endoscope objective made of one lens with gradient index, 71.5 degrees, f/3.04

- lens: US4755029A/embodiment-16
- source: US4755029A
- example: Embodiment 16, in text.md
- type: endoscope objective
- elements: 2
- surfaces: sphere
- materials: gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.236
- f_number: 3.04
- half_field_deg: 35.75
- wavelength_um: 0.5876
- reading: AI

## Description

A tiny objective for the tip of a thin endoscope, by Olympus. It is a single lens whose index falls
from the axis to the edge, so that the inside of the glass bends the light too. The rear surface is
curved as well, which makes the angle of view wide.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Gradient index: n(r) = N0 + N1 r² + N2 r⁴ + … in the material, where r is the distance from the
  axis. The index does not change along z.

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.75 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.5 | 1.51633 / 64.15 | cover glass |
| 2 | infinity | 0 | air |  |
| 3 | infinity | 0.05 | air | stop |
| 4 | 0.45 | 0.3785 | gradient 1 | lens with gradient index |
| 5 | -0.3 | 0.100546 | air |  |

Materials are index / Abbe number. For `gradient` see the next table.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 | N4 | N5 | N6 | N7 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.5876 | 1.65 | -3.3 | 49.5 | 19.8 | -702.9 | -1999.8 | 16968.6 | 102366 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.236 | mm | 0.0009 | printed | header of the embodiment |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not print the image distance. The last thickness is the calculated focus for a far
  object.
- The text prints the image height 0.15 for this field, with no word on the object distance. For a
  far object the image height is a few percent smaller, so it is not compared.
- The patent prints the index as n(r)² = 1.65² (1 - (g r)² + h4 (g r)⁴ + h6 (g r)⁶), with g = 2, h4
  = 4, h6 = -1.5. The table has the same function as a power series of n. It agrees within 0.000001
  up to r = 0.175.
- The table was read by an AI from the text of the patent and traced before it was taken.
