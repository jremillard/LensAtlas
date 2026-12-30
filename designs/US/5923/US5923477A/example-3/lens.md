# Head-mounted display with a tilted concave mirror and a relay lens, 50 x 38.5 degrees

- lens: US5923477A/example-3
- source: US5923477A
- example: Example 3
- type: head-mounted display
- elements: 5
- surfaces: anamorphic asphere, even asphere, sphere, mirror, tilted and decentered
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- half_field_deg: 25
- wavelength_um: 0.5876
- reading: AI

## Description

Optics of a display worn on the head, by Olympus. It is listed from the eye to the display, against
the light. The eye looks through a front mirror and a single positive lens before the eye at an
intermediate picture that a relay of three tilted lens groups makes of the small display. The
concave mirror is tilted by 35 degrees, so that the display and the relay lie beside the head.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface. The axes do not
  turn around at a mirror, so after the mirror the light runs against z.
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z. A positive tilt about x turns the z axis
  towards -y, a positive tilt about y turns it towards +x. Its thickness follows the new z axis.
- The plane of symmetry is the YZ plane. When the display is worn, y is the horizontal direction.
- The field is 25 degrees to each side along x and 19.25 degrees along y.
- Anamorphic asphere: z = (cx x² + cy y²) / (1 + sqrt(1 - (1+Kx) cx² x² - (1+Ky) cy² y²)) + AR
  ((1-AP) x² + (1+AP) y²)² + BR ((1-BP) x² + (1+BP) y²)³, with cx = 1/(radius x) and cy = 1/(radius
  y).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 10.
- Half field: 25 degrees.
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 17, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 23 | air | exit pupil at the eye, stop |
| 2 | sphere | 82.081 | 5 | 1.5163 / 64.1 | surface 2 in the patent |
| 3 | sphere | -1088.513 | 17 | air | surface 3 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | anamorphic asphere | y: -63.745, x: -42.734 | -28.9023106 | mirror | surface 4 in the patent, concave mirror |
| 6 | coordinate break |  | 0 |  |  |
| 7 | even asphere | -264.626 | -5.639 | 1.5163 / 64.1 | surface 5 in the patent |
| 8 | even asphere | 755.504 | -10.364 | air | surface 6 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | even asphere | -21.15 | -6.903 | 1.5163 / 64.1 | surface 7 in the patent |
| 11 | even asphere | 23.469 | -15.003 | air | surface 8 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | -25 | -10.196 | 1.62299 / 58.2 | surface 9 in the patent |
| 14 | sphere | 14.28 | -1 | 1.80518 / 25.4 | surface 10 in the patent |
| 15 | sphere | 26.087 | -12.228 | air | surface 11 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | sphere | infinity |  |  | image, the display |

Materials are index / Abbe number.

| surface | Kx | Ky | AR | BR | AP | BP |
|---|---|---|---|---|---|---|
| 5 | 0 | 0 | 8.46355E-07 | 7.30307E-10 | -0.208795 | -0.375464 |

| surface | K | A4 | A6 |
|---|---|---|---|
| 7 | 0 | -7.39939E-07 | -1.36402E-09 |
| 8 | 0 | -3.88041E-06 | 1.22666E-09 |
| 10 | 0 | 3.61789E-05 | -2.17479E-08 |
| 11 | 0 | -2.88721E-05 | 8.83042E-09 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 4 | 0 | 0 | -35 | 0 | 0 | decenter first |
| 6 | 0 | -50.9738283 | 2.613 | 0 | 0 | decenter first |
| 9 | 0 | 18.781 | -34.58 | 0 | 0 | decenter first |
| 12 | 0 | -3.852 | 6.201 | 0 | 0 | decenter first |
| 16 | 0 | -4.033 | -53.309 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | height y of the chief ray in the image plane | field 0 | 0 | mm | 0.15 | printed | Example 3, text.md: place of the middle of the display (Y of the last surface) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the mirror and the first relay lens from the eye, the other groups and the
  display from the axis before. The coordinate breaks here were calculated from these numbers.
- Ray trace, for a pupil of 4 mm: the chief ray of the middle meets the display 0.03 mm from its
  center, and the spots have an RMS radius of 42 to 89 um. The picture is 15.4 mm large along x for
  ±25 degrees and 15.8 mm along y for ±17 degrees. The patent does not print the size of the
  display.
- The table was read by an AI from the text of the patent and traced before it was taken.
