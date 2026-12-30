# Head-mounted display with a tilted concave mirror and a relay lens, 50 x 38.5 degrees

- lens: US5923477A/example-2
- source: US5923477A
- example: Example 2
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
the light. The eye looks through a prism whose back is the mirror at an intermediate picture that a
relay of three tilted lens groups makes of the small display. The concave mirror is tilted by 35
degrees, so that the display and the relay lie beside the head.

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
- Image: surface 18, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 23 | air | exit pupil at the eye, stop |
| 2 | sphere | 103 | 22 | 1.5163 / 64.1 | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | anamorphic asphere | y: -79.782, x: -49.639 | -16.1655063 | mirror | surface 3 in the patent, concave mirror |
| 5 | coordinate break |  | 0 |  |  |
| 6 | anamorphic asphere | y: -15.885, x: -16.732 | -15.8636528 | air | surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | even asphere | -27.024 | -10.463 | 1.5163 / 64.1 | surface 5 in the patent |
| 9 | even asphere | 25.179 | -12.719 | air | surface 6 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | even asphere | -38.92 | -9.85 | 1.5163 / 64.1 | surface 7 in the patent |
| 12 | even asphere | 25.441 | -12.706 | air | surface 8 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | sphere | -38.531 | -10.276 | 1.62299 / 58.2 | surface 9 in the patent |
| 15 | sphere | 13.222 | -1 | 1.80518 / 25.4 | surface 10 in the patent |
| 16 | sphere | 19.564 | -11.069 | air | surface 11 in the patent |
| 17 | coordinate break |  | 0 |  |  |
| 18 | sphere | infinity |  |  | image, the display |

Materials are index / Abbe number.

| surface | Kx | Ky | AR | BR | AP | BP |
|---|---|---|---|---|---|---|
| 4 | 0 | 0 | 2.34914E-07 | 6.18394E-10 | -0.541593 | -0.153116 |
| 6 | 0 | 0 | -1.37862E-10 | 5.35529E-08 | 513.779 | 1.00607 |

| surface | K | A4 | A6 |
|---|---|---|---|
| 8 | 0 | 1.70278E-05 | 2.62812E-08 |
| 9 | 0 | -8.86697E-06 | 9.39576E-09 |
| 11 | 0 | 1.93936E-05 | -4.69704E-08 |
| 12 | 0 | -3.54443E-05 | 3.90162E-08 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | -35 | 0 | 0 | decenter first |
| 5 | 0 | -20.4994343 | -9.284 | 0 | 0 | decenter first |
| 7 | 0 | -3.5556501 | -15.62 | 0 | 0 | decenter first |
| 10 | 0 | -1.879 | 1.883 | 0 | 0 | decenter first |
| 13 | 0 | -8.467 | -12.557 | 0 | 0 | decenter first |
| 17 | 0 | -0.06 | -42.451 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | height y of the chief ray in the image plane | field 0 | 0 | mm | 0.15 | printed | Example 2, text.md: place of the middle of the display (Y of the last surface) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives each surface in its own way: the mirror and the first relay lens from the eye,
  the last prism face and the display from the axis before. The coordinate breaks here were
  calculated from these numbers.
- Ray trace, for a pupil of 4 mm: the chief ray of the middle meets the display 0.06 mm from its
  center, and the spots have an RMS radius of 23 to 83 um. The picture is 16.2 mm large along x for
  ±25 degrees and 15.9 mm along y for ±17 degrees. Part of the light at +19.25 degrees in y misses
  the steep last face of the prism. The patent does not print the size of the display.
- The table was read by an AI from the text of the patent and traced before it was taken.
