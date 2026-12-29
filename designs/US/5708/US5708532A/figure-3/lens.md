# Double-sided telecentric measuring lens, magnification -0.25

- lens: US5708532A/figure-3
- source: US5708532A
- example: FIG. 3, tables in text.md
- type: inspection lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -0.25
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

- Object at a distance of 294 from surface 1.
- Stop: surface 8.
- Numerical aperture at the object 0.035.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 243.547 | 17 | 1.4996/66.7 |  |
| 2 | -88.326 | 8.6 | 1.6072/37.8 |  |
| 3 | -342.441 | 82.4 | air |  |
| 4 | 72.157 | 12 | 1.6413/55.1 |  |
| 5 | 78.537 | 163.7 | air |  |
| 6 | 47.746 | 22.8 | 1.5848/40.6 |  |
| 7 | 29.641 | 4.75 | air |  |
| 8 | infinity | 23.2 | air | stop |
| 9 | -15.845 | 11.39 | 1.5848/40.6 |  |
| 10 | -28.247 | 13.5 | air |  |
| 11 | 597.046 | 5.7 | 1.6413/55.1 |  |
| 12 | -40.965 | 3.1 | air |  |
| 13 | 127.464 | 2 | 1.6072/37.8 |  |
| 14 | 22.14 | 9.6 | 1.4891/70.2 |  |
| 15 | -130.882 | 86.40875 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -0.25 |  | 0.0025 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance: the patent gives the range 246 to 342 from the first lens. Its middle is used
  here.
- Lengths: the patent prints the two groups, their focal lengths (228 and 57) and the distances of
  their focal points behind the last lens (4.75 and 23.2). The space between the groups follows from
  them, because the stop is in both focal points.
- Aperture: the patent gives an aperture of 0.14 on the side of the image. The value at the object
  is this times the magnification.
- Lengths are printed without a unit ("the same distance units"). Millimeters are taken.
- The patent prints the first radius as 243,547 with a comma. This is 243.547.
- Misprint: the patent prints r_5 = -78.537. With it the focal length of the object-side group is
  38.1 instead of 228. With the plus sign the focal length and the focal point fit the printed
  values, so +78.537 is used.
- The image-side group is the one of FIG. 1, as the text says.
- Distance from the object to the image: the patent prints 505 to 595. The table gives 715 to 805,
  exactly 210 more at both ends, so the printed numbers are taken for a mistake in the sum and are
  not compared.
- The table was read by an AI from the text of the patent and traced before it was taken.
