# Zoom lens for a video camera, f = 3.595 to 33.672 mm

- lens: US6441968B1/example-9
- source: US6441968B1
- example: Ninth example, Tables 25 to 27
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.595 to 33.672
- f_number: 1.79 to 2.71
- half_field_deg: 3.495 to 31.755
- wavelength_um: 0.5876
- reading: AI

## Description

A small zoom lens by Matsushita for video cameras with a zoom range of 9.4. Four groups: the first
and the third stand still, the second zooms and the fourth keeps the picture sharp. Four aspheric
surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 3.595 | 1.79 | 31.755 | 0.5 | 9.187 | 5.093 | 1 |
| 2 | 15.341 | 2.18 | 7.77 | 6.82 | 2.867 | 1.937 | 4.156 |
| 3 | 33.672 | 2.71 | 3.495 | 8.888 | 0.799 | 5.093 | 1 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.817 | 0.65 | 1.80518 / 25.4 |  |
| 2 | 13.418 | 4.3 | 1.60311 / 60.7 |  |
| 3 | -57.282 | 0.15 | air |  |
| 4 | 10.62 | 2.25 | 1.69680 / 55.5 |  |
| 5 | 28.223 | d5 | air |  |
| 6 | 28.223 | 0.5 | 1.77250 / 49.6 |  |
| 7 | 3.467 | 1.75 | air |  |
| 8 | -4.893 | 0.55 | 1.66547 / 55.2 | asphere |
| 9 | 4.045 | 1.8 | 1.80518 / 25.4 |  |
| 10 | infinity | d10 | air |  |
| 11 | infinity | 0.71 | air | stop (our reading, see the notes) |
| 12 | 7.113 | 2.6 | 1.60602 / 57.7 | asphere |
| 13 | -13.648 | 0.1 | air | asphere |
| 14 | 11.428 | 1.7 | 1.60602 / 57.7 |  |
| 15 | -12.393 | 0.15 | air |  |
| 16 | -182.708 | 0.5 | 1.84666 / 23.9 |  |
| 17 | 5.995 | d17 | air |  |
| 18 | 6.769 | 2 | 1.51450 / 63.1 | asphere |
| 19 | -63.213 | d19 | air |  |
| 20 | infinity | 3.6 | 1.51633 / 64.1 | filter and cover plate |
| 21 | infinity | 1.233432 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 8 | 0.572706 | 6.18988E-04 | -7.79164E-05 |
| 12 | -0.918792 | -6.25494E-04 | -3.11196E-06 |
| 13 | -10.0164 | -4.02041E-05 | -4.08879E-07 |
| 18 | 0.787197 | -6.77046E-04 | -2.70635E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.595 | mm | 0.0144 | printed | table of the variable distances |
| f_2 | focal length | position 2 | 15.341 | mm | 0.0614 | printed | table of the variable distances |
| f_3 | focal length | position 3 | 33.672 | mm | 0.135 | printed | table of the variable distances |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table leaves out 0.71 mm of air between the second and the third group. With d_10 as printed
  the focal lengths would be 7 to 15 percent too long and the image would move by half a millimeter
  while zooming. With 0.71 mm more at every position the printed focal lengths follow and the image
  stands still. The same missing distance (0.71 to 0.86) shows up in all ten examples of the patent,
  so it is no single misprint. It is listed here as the space behind the stop: many lenses of this
  kind have the diaphragm there, and d_10 seems to end at it. This place of the stop is a reading of
  LensAtlas and is not printed.
- The surfaces of the patent behind d_10 have the number of the table minus one.
- In the text the powers of ten of the aspheric table are torn off and stand behind the numbers.
  They were put back in the order that gives sharp pictures at three zoom positions and three
  angles.
- The table was read by an AI from the text of the patent and traced before it was taken.
