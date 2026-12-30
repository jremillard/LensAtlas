# Zoom lens for a video camera, f = 3.629 to 33.966 mm

- lens: US6441968B1/example-8
- source: US6441968B1
- example: Eighth example, Tables 22 to 24
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.629 to 33.966
- f_number: 1.8 to 2.74
- half_field_deg: 3.455 to 31.52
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
| 1 | 3.629 | 1.8 | 31.52 | 0.5 | 9.187 | 5.093 | 1 |
| 2 | 15.513 | 2.21 | 7.67 | 6.82 | 2.867 | 1.866 | 4.227 |
| 3 | 33.966 | 2.74 | 3.455 | 8.886 | 0.801 | 5.093 | 1 |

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
| 9 | 4.405 | 1.55 | 1.80518 / 25.4 |  |
| 10 | infinity | d10 | air |  |
| 11 | infinity | 0.84 | air | stop (our reading, see the notes) |
| 12 | 6.489 | 2.9 | 1.60602 / 57.7 | asphere |
| 13 | -11.66 | 0.1 | air | asphere |
| 14 | 11.866 | 1.4 | 1.60602 / 57.7 |  |
| 15 | -14.736 | 0.15 | air |  |
| 16 | -149.337 | 0.5 | 1.84666 / 23.9 |  |
| 17 | 5.708 | d17 | air |  |
| 18 | 6.773 | 2 | 1.51450 / 63.1 | asphere |
| 19 | -62.784 | d19 | air |  |
| 20 | infinity | 3.6 | 1.51633 / 64.1 | filter and cover plate |
| 21 | infinity | 1.207249 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 8 | 0.572706 | 6.18988E-04 | -7.79164E-05 |
| 12 | -0.904938 | -6.20804E-04 | 5.35921E-07 |
| 13 | -7.61315 | -4.08628E-05 | 4.08879E-07 |
| 18 | 0.927471 | -6.45963E-04 | -3.45782E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.629 | mm | 0.025 | printed | table of the variable distances |
| f_2 | focal length | position 2 | 15.513 | mm | 0.109 | printed | table of the variable distances |
| f_3 | focal length | position 3 | 33.966 | mm | 0.238 | printed | table of the variable distances |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table leaves out 0.84 mm of air between the second and the third group. With d_10 as printed
  the focal lengths would be 7 to 15 percent too long and the image would move by half a millimeter
  while zooming. With 0.84 mm more at every position the printed focal lengths follow and the image
  stands still. The same missing distance (0.71 to 0.86) shows up in all ten examples of the patent,
  so it is no single misprint. It is listed here as the space behind the stop: many lenses of this
  kind have the diaphragm there, and d_10 seems to end at it. This place of the stop is a reading of
  LensAtlas and is not printed.
- The surfaces of the patent behind d_10 have the number of the table minus one.
- The focal lengths follow within 0.6 percent only, and the image moves by 0.15 mm while zooming. No
  single misprint explains it.
- In the text the powers of ten of the aspheric table are torn off and stand behind the numbers.
  They were put back in the order that gives sharp pictures at three zoom positions and three
  angles.
- The table was read by an AI from the text of the patent and traced before it was taken.
