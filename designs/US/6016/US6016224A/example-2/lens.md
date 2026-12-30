# Multiple image system for parallel image processing, 3 elements, example 2

- lens: US6016224A/example-2
- source: US6016224A
- example: Example 2, in text.md, in text.md
- type: imaging system with a lens array
- elements: 3
- surfaces: 5
- materials: refractive index
- configurations: 1
- object: finite
- numerical_aperture: 0.035
- wavelength_um: 0.6563
- reading: AI

## Description

A system that makes many small copies of one picture side by side, for optical computing, by
Olympus. A large front lens turns the light of every object point into a parallel beam. An array
of tiny lenses behind it, each of ordinary glass, forms one copy each. The file holds the front
lens and the small lens on the axis.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the C line (656.3 nm).

## System

- Object at a distance of 96.5243 from surface 1.
- Stop: surface 4.
- Aperture: 1.4 mm diameter at the stop.
- Field: object heights up to 7.1.
- Wavelengths: 0.6563 um. The main one is 0.6563 um.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 210.59274 | 4.441881 | 1.514322 | element 1 |
| 2 | sphere | -31.03507 | 1.7 | 1.64209 | element 2 |
| 3 | sphere | -54.86865 | 20 | air |  |
| 4 | sphere | 10.27709 | 0.95 | 1.513855 | element 3, one small lens of the array |
| 5 | plane | infinity | 19.37604 | air |  |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fo | focal length of the front lens | surfaces 1 to 3 | 100 | mm | 0.4 | printed | text.md, end of the table |
| fi | focal length of the small lens | surfaces 4 to 5 | 20 | mm | 0.04 | printed | text.md, end of the table |
| m | magnification |  | -0.2 |  | 0.003 | printed | text.md, end of the table |
| image | paraxial image distance | from the last surface | 19.37604 | mm | 0.02 | printed | text.md, d_i |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aperture is that of one small lens: 2 x 20 x 0.035. The front lens is much wider, with a
  numerical aperture of 0.15 at the object, so that the beams of all small lenses fit in. A small
  lens beside the axis gets its light at the same angles, only from another part of the front
  lens.
- The object height is the printed image height 1.42 divided by the magnification.
- The number of small lenses and their distance are not in the table: the distance is given as q/p
  = 1, the picture is as large as the step of the array.
- The table was read by an AI from the text of the patent and traced before it was taken.
