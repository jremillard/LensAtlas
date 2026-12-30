# Head-mounted display with a tilted concave mirror and a relay lens, 50 x 38.5 degrees

- lens: US5923477A/example-1
- source: US5923477A
- example: Example 1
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
| 2 | sphere | 162.671 | 22 | 1.5163 / 64.1 | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | anamorphic asphere | y: -71.084, x: -45.105 | -17.1205111 | mirror | surface 3 in the patent, concave mirror |
| 5 | coordinate break |  | 0 |  |  |
| 6 | anamorphic asphere | y: -13.571, x: -13.56 | -12.6945308 | air | surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | even asphere | -28.05 | -8.697 | 1.5163 / 64.1 | surface 5 in the patent |
| 9 | even asphere | 22.469 | -12.651 | air | surface 6 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | even asphere | -18.793 | -4.174 | 1.5163 / 64.1 | surface 7 in the patent |
| 12 | even asphere | 26.095 | -7.057 | air | surface 8 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | sphere | -16.57 | -7.667 | 1.62299 / 58.2 | surface 9 in the patent |
| 15 | sphere | 10.234 | -1 | 1.80518 / 25.4 | surface 10 in the patent |
| 16 | sphere | 16.822 | -6.717 | air | surface 11 in the patent |
| 17 | coordinate break |  | 0 |  |  |
| 18 | sphere | infinity |  |  | image, the display |

Materials are index / Abbe number.

| surface | Kx | Ky | AR | BR | AP | BP |
|---|---|---|---|---|---|---|
| 4 | 0 | 0 | 3.42218E-07 | 6.06831E-10 | -0.570899 | -0.119781 |
| 6 | 0 | 0 | -1.67766E-10 | 1.7493E-07 | 399.476 | 0.740068 |

| surface | K | A4 | A6 |
|---|---|---|---|
| 8 | 0 | 2.18511E-05 | 1.6351E-08 |
| 9 | 0 | -7.03059E-06 | 1.63404E-08 |
| 11 | 0 | 2.91787E-05 | 1.55686E-07 |
| 12 | 0 | -8.82162E-05 | 3.1571E-07 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | -35 | 0 | 0 | decenter first |
| 5 | 0 | -19.1355461 | -11.705 | 0 | 0 | decenter first |
| 7 | 0 | -2.0979264 | -13.177 | 0 | 0 | decenter first |
| 10 | 0 | -1.816 | -10.266 | 0 | 0 | decenter first |
| 13 | 0 | -3.599 | -3.783 | 0 | 0 | decenter first |
| 17 | 0 | 0.98 | -30.064 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | height y of the chief ray in the image plane | field 0 | 0 | mm | 0.15 | printed | Example 1, text.md: place of the middle of the display (Y of the last surface) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives each surface in its own way: the mirror and the first relay lens from the eye,
  the last prism face and the display from the axis before. The coordinate breaks here were
  calculated from these numbers.
- Ray trace, for a pupil of 4 mm: the chief ray of the middle meets the display 0.07 mm from its
  center, and the spots have an RMS radius of 29 to 47 um. The picture is 10.3 mm large along x for
  ±25 degrees and 9.0 mm along y for ±17 degrees. Part of the light at +19.25 degrees in y misses
  the steep last face of the prism. The patent does not print the size of the display.
- The table was read by an AI from the text of the patent and traced before it was taken.
