# Multiple image system for parallel image processing, 8 elements, example 11

- lens: US6016224A/example-11
- source: US6016224A
- example: Example 11, in text.md, in text.md
- type: imaging system with a lens array
- elements: 8
- surfaces: 16
- materials: gradient index and model glass
- configurations: 1
- object: finite
- numerical_aperture: 0.049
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

- Object at a distance of 28.574 from surface 1.
- Stop: surface 14.
- Aperture: 0.98 mm diameter at the stop.
- Field: object heights up to 5.68.
- Wavelengths: 0.5876, 0.4861, 0.6563 um. The main one is 0.5876 um.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 363.534 | 10.52 | 1.79952 / 42.24 | element 1 |
| 2 | sphere | -57.485 | 0.1 | air |  |
| 3 | sphere | 44.559 | 7.778 | 1.7725 / 49.58 | element 2 |
| 4 | sphere | -1342.402 | 0.1 | air |  |
| 5 | sphere | 29.301 | 8.351 | 1.6968 / 55.48 | element 3 |
| 6 | sphere | -28232.124 | 3.2 | 1.84666 / 23.88 | element 4 |
| 7 | sphere | 19.554 | 14.329 | air |  |
| 8 | sphere | -21.384 | 9.766 | 1.74 / 28.29 | element 5 |
| 9 | sphere | -364.795 | 1.423 | air |  |
| 10 | sphere | -74.235 | 8.817 | 1.834 / 37.2 | element 6 |
| 11 | sphere | -39.669 | 0.1 | air |  |
| 12 | sphere | 406.78 | 7.766 | 1.83481 / 42.79 | element 7 |
| 13 | sphere | -74.063 | 10 | air |  |
| 14 | plane | infinity | 0 | air | stop |
| 15 | plane | infinity | 1.458 | gradient | element 8, one small lens of the array |
| 16 | plane | infinity | 9.691 | air |  |

Materials are index / Abbe number, or the gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.65 | -0.03433 | 0.000452 |
| 1 | 0.4861 | 1.6591 | -0.03438 | 0.000453 |
| 1 | 0.6563 | 1.6461 | -0.03431 | 0.000451 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fo | focal length of the front lens | surfaces 1 to 13 | 50 | mm | 0.2 | printed | text.md, end of the table |
| fi | focal length of the small lens | surfaces 14 to 16 | 10 | mm | 0.18 | printed | text.md, end of the table |
| m | magnification |  | -0.2 |  | 0.003 | printed | text.md, end of the table |
| image | paraxial image distance | from the last surface | 9.691 | mm | 0.02 | printed | text.md, d_i |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints N10 for the d and F lines without a minus sign. Condition (3) of the same
  example has it, the patent demands N10 < 0, and only so the lens has the printed focal length.
- N10 for the C line is printed as -0.0431. The d and F lines have -0.03433 and -0.03438, so a 3
  was lost: -0.03431.
- The aperture is that of one small lens: 2 x 10 x 0.049. The front lens is much wider, with a
  numerical aperture of 0.417 at the object, so that the beams of all small lenses fit in. A small
  lens beside the axis gets its light at the same angles, only from another part of the front
  lens.
- The object height is the printed image height 1.136 divided by the magnification.
- The number of small lenses and their distance are not in the table: the distance is given as q/p
  = 1, the picture is as large as the step of the array.
- The table was read by an AI from the text of the patent and traced before it was taken.
