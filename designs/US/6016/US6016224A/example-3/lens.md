# Multiple image system for parallel image processing, 4 elements, example 3

- lens: US6016224A/example-3
- source: US6016224A
- example: Example 3, in text.md, in text.md
- type: imaging system with a lens array
- elements: 4
- surfaces: 9
- materials: gradient index and refractive index
- configurations: 1
- object: finite
- numerical_aperture: 0.069
- wavelength_um: 0.6563
- reading: AI

## Description

A system that makes many small copies of one picture side by side, for optical computing, by
Olympus. A large front lens turns the light of every object point into a parallel beam. An array
of tiny lenses behind it, each with an index that falls from its axis to its rim, forms one copy
each. The file holds the front lens and the small lens on the axis.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the C line (656.3 nm).
- Index of the gradient glass: n(r) = N0 + N1 r² + N2 r⁴, where r is the distance from the axis.
  It does not change along the axis.

## System

- Object at a distance of 61.9407 from surface 1.
- Stop: surface 7.
- Aperture: 1.38 mm diameter at the stop.
- Field: object heights up to 14.2.
- Wavelengths: 0.6563 um. The main one is 0.6563 um.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 66.3792 | 6.038 | 1.810753 | element 1 |
| 2 | sphere | -68.7 | 6.3986 | air |  |
| 3 | sphere | -33.2868 | 6.1175 | 1.714361 | element 2 |
| 4 | sphere | 60.121 | 20.0539 | air |  |
| 5 | sphere | -175.1798 | 6.5098 | 1.725104 | element 3 |
| 6 | sphere | -38.0591 | 5 | air |  |
| 7 | plane | infinity | 0.1 | air | stop |
| 8 | sphere | -2.6918 | 2.8726 | gradient | element 4, one small lens of the array |
| 9 | sphere | -41.9494 | 11.44652 | air |  |

Materials are the refractive index, or the gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.6563 | 1.6461 | -0.05013 | 0.001723 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fo | focal length of the front lens | surfaces 1 to 6 | 100 | mm | 0.4 | printed | text.md, end of the table |
| fi | focal length of the small lens | surfaces 7 to 9 | 10 | mm | 0.04 | printed | text.md, end of the table |
| m | magnification |  | -0.1 |  | 0.003 | printed | text.md, end of the table |
| image | paraxial image distance | from the last surface | 11.44652 | mm | 0.02 | printed | text.md, d_i |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aperture is that of one small lens: 2 x 10 x 0.069. The front lens is much wider, with a
  numerical aperture of 0.2 at the object, so that the beams of all small lenses fit in. A small
  lens beside the axis gets its light at the same angles, only from another part of the front
  lens.
- The object height is the printed image height 1.42 divided by the magnification.
- The number of small lenses and their distance are not in the table: the distance is given as q/p
  = 1, the picture is as large as the step of the array.
- The table was read by an AI from the text of the patent and traced before it was taken.
