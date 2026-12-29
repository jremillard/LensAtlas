# Double-sided telecentric measuring lens, magnification -1

- lens: US5708532A/figure-1
- source: US5708532A
- example: FIG. 1, tables in text.md
- type: inspection lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -1
- numerical_aperture: 0.14
- wavelength_um: 0.54607
- reading: AI

## Description

A lens for measuring parts with an electronic camera without touching them, by Schneider Kreuznach,
from the patent "Double-sided telecentric measurement objective". It is telecentric on both sides:
the picture has the same size when the part or the camera moves a little along the axis. Two groups
of four lenses stand on both sides of a stop, which is in the focal point of both.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), and so is the Abbe number.

## System

- Object at a distance of 74 from surface 1.
- Stop: surface 8.
- Numerical aperture at the object 0.14.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 130.882 | 9.6 | 1.4891/70.2 |  |
| 2 | -22.14 | 2 | 1.6072/37.8 |  |
| 3 | -127.464 | 3.1 | air |  |
| 4 | 40.965 | 5.7 | 1.6413/55.1 |  |
| 5 | -597.046 | 13.5 | air |  |
| 6 | 28.247 | 11.39 | 1.5848/40.6 |  |
| 7 | 15.845 | 23.2 | air |  |
| 8 | infinity | 23.2 | air | stop |
| 9 | -15.845 | 11.39 | 1.5848/40.6 |  |
| 10 | -28.247 | 13.5 | air |  |
| 11 | 597.046 | 5.7 | 1.6413/55.1 |  |
| 12 | -40.965 | 3.1 | air |  |
| 13 | 127.464 | 2 | 1.6072/37.8 |  |
| 14 | 22.14 | 9.6 | 1.4891/70.2 |  |
| 15 | -130.882 | 73.48446 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -1 |  | 0.004 | printed | text |
| object_image_distance | distance from the object to the image | object distance 74 | 284 | mm | 3 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance: the patent gives the range 71 to 77 from the first lens. Its middle is used here.
- Lengths: the patent prints the two groups, their focal lengths (57 and 57) and the distances of
  their focal points behind the last lens (23.2 and 23.2). The space between the groups follows from
  them, because the stop is in both focal points.
- Aperture: the patent gives an aperture of 0.14 on the side of the image. The value at the object
  is this times the magnification.
- Lengths are printed without a unit ("the same distance units"). Millimeters are taken.
- The table was read by an AI from the text of the patent and traced before it was taken.
