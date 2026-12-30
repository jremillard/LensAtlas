# Gradient rod of a lens array for copiers and scanners, 1:1 upright, n0 = 1.6, half angle 15 degrees

- lens: US6031668A/rod-a5
- source: US6031668A
- example: Table 1, condition A5
- type: lens array for scanning
- elements: 1
- surfaces: sphere
- materials: gradient index
- configurations: 1
- object: finite
- magnification: 1.0
- wavelength_um: 0.5876
- reading: AI

## Description

A glass thread, 0.3 mm thick, with flat ends. Its index falls from the axis outward, and that alone
makes the picture. A row of many such rods, side by side, copies a line of a page at its own size
onto a sensor or a drum. By Nippon Sheet Glass. Its optical path is so long that the picture stands
upright, so that the pictures of all rods join.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index is for 587.6 nm.
- Gradient index: n(r) = N0 + N1 r² + N2 r⁴ + N3 r⁶ in the material, where r is the distance from
  the axis in mm. The index does not change along z.

## System

- Object at a distance of 1.6208 from surface 1.
- Stop: surface 1.
- Aperture: 0.3 mm diameter at the stop.
- Field: object heights up to 0.45.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 3.503 | gradient | rod |
| 2 | infinity | 1.6208 | air |  |

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.6 | -0.951928 | 0.849532 | -11.3999 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 1 |  | 0.004 | printed | text, one-to-one upright image |
| bf | distance from the rod to the picture |  | 1.6208 | mm | 0.0065 | printed | Table 1, L_0 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distances to the page and to the picture are equal and printed as L_0. With the printed g, n_0
  and length the picture lies exactly there and is upright and of the same size.
- The patent writes the index as n² = n_0² (1 - (g r)² + h_4 (g r)⁴ + h_6 (g r)⁶). Here it is
  expanded into powers of r. g = 1.09083 per mm, effective radius 0.15 mm.
- The table does not give h_4 and h_6. The patent gives a range of good values for each rod. The
  middle of this range is used, h_4 = 1 and h_6 = -8.833, from its equations 63 to 65 for one row of
  rods.
- The rod accepts light up to 15 degrees from the axis at its center. Its picture field is 1.5 rod
  diameters in radius.
- The table was read by an AI from the text of the patent and traced before it was taken.
