# Zoom lens for a video camera, f = 3.756 to 35.177 mm

- lens: US6441968B1/example-5
- source: US6441968B1
- example: Fifth example, Tables 13 to 15
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.756 to 35.177
- f_number: 1.87 to 2.83
- half_field_deg: 3.335 to 30.595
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

| position | focal length | F-number | half field (deg) | d5 | d10 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 3.756 | 1.87 | 30.595 | 0.5 | 9.187 | 5.093 | 1 |
| 2 | 16.322 | 2.32 | 7.31 | 6.821 | 2.866 | 1.568 | 4.525 |
| 3 | 35.177 | 2.83 | 3.335 | 8.887 | 0.8 | 5.093 | 1 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.964 | 0.65 | 1.80518 / 25.4 |  |
| 2 | 13.288 | 4.3 | 1.60311 / 60.7 |  |
| 3 | -55.675 | 0.15 | air |  |
| 4 | 10.628 | 2.25 | 1.69680 / 55.5 |  |
| 5 | 29.325 | d5 | air |  |
| 6 | 29.325 | 0.5 | 1.77250 / 49.6 |  |
| 7 | 3.48 | 1.7 | air |  |
| 8 | -5.161 | 0.55 | 1.66547 / 55.2 | asphere |
| 9 | 3.881 | 1.55 | 1.80518 / 25.4 |  |
| 10 | 110.411 | d10 | air |  |
| 11 | infinity | 0.85 | air | stop (our reading, see the notes) |
| 12 | 5.465 | 2.9 | 1.60602 / 57.7 | asphere |
| 13 | -8.743 | 0.1 | air | asphere |
| 14 | 12.309 | 1.4 | 1.60602 / 57.7 |  |
| 15 | -350 | 0.5 | 1.84666 / 23.9 |  |
| 16 | 5.504 | d16 | air |  |
| 17 | 6.705 | 2 | 1.51450 / 63.1 | asphere |
| 18 | -70.043 | d18 | air |  |
| 19 | infinity | 3.6 | 1.51633 / 64.1 | filter and cover plate |
| 20 | infinity | 1.025763 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 8 | 0.0437945 | 3.38447E-04 | -1.42403E-04 |
| 12 | -0.989145 | -6.10688E-04 | 8.76101E-06 |
| 13 | -3.84511 | -7.13442E-05 | -2.74903E-06 |
| 17 | 0.307495 | -4.394E-04 | -3.24801E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.756 | mm | 0.015 | printed | table of the variable distances |
| f_2 | focal length | position 2 | 16.322 | mm | 0.0653 | printed | table of the variable distances |
| f_3 | focal length | position 3 | 35.177 | mm | 0.141 | printed | table of the variable distances |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table leaves out 0.85 mm of air between the second and the third group. With d_10 as printed
  the focal lengths would be 7 to 15 percent too long and the image would move by half a millimeter
  while zooming. With 0.85 mm more at every position the printed focal lengths follow and the image
  stands still. The same missing distance (0.71 to 0.86) shows up in all ten examples of the patent,
  so it is no single misprint. It is listed here as the space behind the stop: many lenses of this
  kind have the diaphragm there, and d_10 seems to end at it. This place of the stop is a reading of
  LensAtlas and is not printed.
- The surfaces of the patent behind d_10 have the number of the table minus one.
- In the text the powers of ten of the aspheric table are torn off and stand behind the numbers.
  They were put back in the order that gives sharp pictures at three zoom positions and three
  angles.
- With a plus sign at the sixth-order term of surface 13 the spots would be half as large (0.013
  instead of 0.029 mm). The printed sign is kept.
- The table was read by an AI from the text of the patent and traced before it was taken.
