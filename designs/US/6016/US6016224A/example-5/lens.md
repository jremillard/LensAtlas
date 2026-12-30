# Multiple image system for parallel image processing, 3 elements, example 5

- lens: US6016224A/example-5
- source: US6016224A
- example: Example 5, in text.md, in text.md
- type: imaging system with a lens array
- elements: 3
- surfaces: 6
- materials: gradient index and model glass
- configurations: 1
- object: finite
- numerical_aperture: 0.07
- wavelength_um: 0.5876, 0.4861, 0.6563
- reading: AI

## Description

A system that makes many small copies of one picture side by side, for optical computing, by
Olympus. A large front lens turns the light of every object point into a parallel beam. An array
of tiny lenses behind it, each with an index that falls from its axis to its rim, forms one copy
each. The file holds the front lens and the small lens on the axis.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index of the gradient glass: n(r) = N0 + N1 r² + N2 r⁴, where r is the distance from the axis.
  It does not change along the axis.

## System

- Object at a distance of 96.524 from surface 1.
- Stop: surface 4.
- Aperture: 1.4 mm diameter at the stop.
- Field: object heights up to 14.2.
- Wavelengths: 0.5876, 0.4861, 0.6563 um. The main one is 0.5876 um.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 210.593 | 4.442 | 1.5168 / 64.12 | element 1 |
| 2 | sphere | -31.035 | 1.7 | 1.64769 / 33.8 | element 2 |
| 3 | sphere | -54.869 | 5 | air |  |
| 4 | plane | infinity | 0.096 | air | stop |
| 5 | sphere | -2.695 | 2.871 | gradient | element 3, one small lens of the array |
| 6 | sphere | -36.027 | 11.471 | air |  |

Materials are index / Abbe number, or the gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.65 | -0.04981 | 0.001685 |
| 1 | 0.4861 | 1.6591 | -0.05025 | 0.001688 |
| 1 | 0.6563 | 1.6461 | -0.04962 | 0.001683 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fo | focal length of the front lens | surfaces 1 to 3 | 100 | mm | 0.4 | printed | text.md, end of the table |
| fi | focal length of the small lens | surfaces 4 to 6 | 10 | mm | 0.04 | printed | text.md, end of the table |
| image | paraxial image distance | from the last surface | 11.471 | mm | 0.02 | printed | text.md, d_i |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints a magnification of -0.200. The two focal lengths, 100 and 10, give -0.100, and
  so does the ray trace. The value of example 6 was copied, it seems.
- The aperture is that of one small lens: 2 x 10 x 0.07. The front lens is much wider, with a
  numerical aperture of 0.152 at the object, so that the beams of all small lenses fit in. A small
  lens beside the axis gets its light at the same angles, only from another part of the front
  lens.
- The object height is the printed image height 1.42 divided by the magnification.
- The number of small lenses and their distance are not in the table: the distance is given as q/p
  = 1, the picture is as large as the step of the array.
- The table was read by an AI from the text of the patent and traced before it was taken.
