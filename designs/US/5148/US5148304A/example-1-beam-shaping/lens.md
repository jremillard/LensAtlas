# Laser beam shaping lens, 3 elements

- lens: US5148304A/example-1-beam-shaping
- source: US5148304A
- example: Example 1, beam shaping lens, in text.md
- type: laser beam shaper
- elements: 3
- surfaces: sphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.78
- reading: AI

## Description

The lens between the laser diode and the turning mirror of a laser scanner, by Dainippon Screen
(Examples 1 and 2 have the same one). A cylindrical lens bends the light only across the scan line,
then a cemented pair makes it parallel along the scan line. Across the scan line the light comes to
a focus on the mirror, so that a tilted facet does no harm.  The table runs from the laser to the
turning mirror.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane.
- Refractive index is at 780 nm.
- Surface 2 is a conic in the XZ plane only: z = c x² / (1 + sqrt(1 - (1+Kx) c² x²)), with c the
  inverse of the x radius. In y it is flat.

## System

- Object at a distance of 6.867 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.1.
- Field: not given.
- Image: surface 6, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: infinity, x: 19.467 | 2.56 | 1.49282 |  |
| 2 | toroid | y: infinity, x: -4.942 | 83.326 | air |  |
| 3 | sphere | 316.949 | 1.5 | 1.60909 |  |
| 4 | sphere | 27.723 | 4 | 1.58251 |  |
| 5 | sphere | -60.664 | 94.655 | air |  |
| 6 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| term | surface 2 |
|---|---|
| Kx | -0.868 |
| Ky | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf_x | paraxial image across the scan line, from the last surface |  | 94.655 | mm | 0.379 | printed | Example 1, in text.md: distance to the turning mirror |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the laser diode, 6.867 mm in front of surface 1. The last distance, 94.655 mm, goes
  to the turning mirror.
- The numerical aperture at the laser is 0.1 in both directions.
- Check: along the scan line the light leaves parallel within 0.02 mrad per mm of beam height;
  across it the focus lies 94.7 mm behind the last surface.
- The table was read by an AI from the text of the patent and traced before it was taken.
