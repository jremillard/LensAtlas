# Multiple image system for parallel image processing, 8 elements, example 4

- lens: US6016224A/example-4
- source: US6016224A
- example: Example 4, in text.md, in text.md
- type: imaging system with a lens array
- elements: 8
- surfaces: 16
- materials: gradient index and refractive index
- configurations: 1
- object: finite
- numerical_aperture: 0.065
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

- Object at a distance of 37 from surface 1.
- Stop: surface 14.
- Aperture: 1.3 mm diameter at the stop.
- Field: object heights up to 7.38.
- Wavelengths: 0.6563 um. The main one is 0.6563 um.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 545.07031 | 4 | 1.79387 | element 1 |
| 2 | sphere | -77.35076 | 0.1 | air |  |
| 3 | sphere | 34.125 | 6.5 | 1.7678 | element 2 |
| 4 | sphere | 121.1521 | 0.1 | air |  |
| 5 | sphere | 29.47525 | 6 | 1.69297 | element 3 |
| 6 | sphere | 90 | 1.65 | 1.83653 | element 4 |
| 7 | sphere | 20.41626 | 17.7 | air |  |
| 8 | sphere | -20.50968 | 1.7 | 1.73244 | element 5 |
| 9 | sphere | -88.94227 | 1.5 | air |  |
| 10 | sphere | -52.65471 | 6 | 1.82738 | element 6 |
| 11 | sphere | -28.76891 | 0.1 | air |  |
| 12 | sphere | -827.04877 | 5.5 | 1.82898 | element 7 |
| 13 | sphere | -62.73182 | 10 | air |  |
| 14 | plane | infinity | 0.07 | air | stop |
| 15 | sphere | -2.6946 | 2.8718 | gradient | element 8, one small lens of the array |
| 16 | sphere | -36.0265 | 11.47274 | air |  |

Materials are the refractive index, or the gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.6563 | 1.6461 | -0.04962 | 0.001683 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fo | focal length of the front lens | surfaces 1 to 13 | 52 | mm | 0.21 | printed | text.md, end of the table |
| fi | focal length of the small lens | surfaces 14 to 16 | 10 | mm | 0.04 | printed | text.md, end of the table |
| m | magnification |  | -0.1923 |  | 0.003 | printed | text.md, end of the table |
| image | paraxial image distance | from the last surface | 11.47274 | mm | 0.02 | printed | text.md, d_i |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aperture is that of one small lens: 2 x 10 x 0.065. The front lens is much wider, with a
  numerical aperture of 0.385 at the object, so that the beams of all small lenses fit in. A small
  lens beside the axis gets its light at the same angles, only from another part of the front
  lens.
- The object height is the printed image height 1.42 divided by the magnification.
- The number of small lenses and their distance are not in the table: the distance is given as q/p
  = 1, the picture is as large as the step of the array.
- The table was read by an AI from the text of the patent and traced before it was taken.
