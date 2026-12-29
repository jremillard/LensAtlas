# Double-sided telecentric measuring lens, magnification -0.5

- lens: US5708532A/figure-2
- source: US5708532A
- example: FIG. 2, tables in text.md
- type: inspection lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -0.5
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

- Object at a distance of 197 from surface 1.
- Stop: surface 8.
- Numerical aperture at the object 0.07.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 163.039 | 12 | 1.4891/70.2 |  |
| 2 | -42.468 | 4 | 1.6072/37.8 |  |
| 3 | -219.485 | 14.72 | air |  |
| 4 | 53.84 | 11.4 | 1.6413/55.1 |  |
| 5 | 96.899 | 42.58 | air |  |
| 6 | 38.188 | 22.78 | 1.5848/40.6 |  |
| 7 | 20.358 | 28.07 | air |  |
| 8 | infinity | 23.2 | air | stop |
| 9 | -15.845 | 11.39 | 1.5848/40.6 |  |
| 10 | -28.247 | 13.5 | air |  |
| 11 | 597.046 | 5.7 | 1.6413/55.1 |  |
| 12 | -40.965 | 3.1 | air |  |
| 13 | 127.464 | 2 | 1.6072/37.8 |  |
| 14 | 22.14 | 9.6 | 1.4891/70.2 |  |
| 15 | -130.882 | 74.13745 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -0.5 |  | 0.005 | printed | text |
| object_image_distance | distance from the object to the image | object distance 197 | 476 | mm | 10 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance: the patent gives the range 185 to 209 from the first lens. Its middle is used
  here.
- Lengths: the patent prints the two groups, their focal lengths (114 and 57) and the distances of
  their focal points behind the last lens (28.07 and 23.2). The space between the groups follows
  from them, because the stop is in both focal points.
- Aperture: the patent gives an aperture of 0.14 on the side of the image. The value at the object
  is this times the magnification.
- Lengths are printed without a unit ("the same distance units"). Millimeters are taken.
- Misprint: the patent prints r_5 = -96.899. With it the focal length of the object-side group is
  36.1 instead of 114. With the plus sign the focal length and the focal point fit the printed
  values, so +96.899 is used.
- The image-side group is the one of FIG. 1, as the text says.
- The table was read by an AI from the text of the patent and traced before it was taken.
