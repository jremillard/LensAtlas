# Zoom lens for a video camera, f = 3.755 to 35.248 mm

- lens: US6441968B1/example-7
- source: US6441968B1
- example: Seventh example, Tables 19 to 21
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.755 to 35.248
- f_number: 1.86 to 2.84
- half_field_deg: 3.325 to 30.565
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
| 1 | 3.755 | 1.86 | 30.565 | 0.5 | 9.187 | 5.093 | 1 |
| 2 | 16.246 | 2.31 | 7.17 | 6.828 | 2.859 | 1.659 | 4.434 |
| 3 | 35.248 | 2.84 | 3.325 | 8.894 | 0.793 | 5.093 | 1 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.176 | 0.65 | 1.80518 / 25.4 |  |
| 2 | 13.288 | 4.3 | 1.60311 / 60.7 |  |
| 3 | -57.245 | 0.15 | air |  |
| 4 | 10.595 | 2.25 | 1.69680 / 55.5 |  |
| 5 | 28.608 | d5 | air |  |
| 6 | 28.606 | 0.5 | 1.77250 / 49.6 |  |
| 7 | 3.459 | 1.75 | air |  |
| 8 | -5.035 | 0.55 | 1.66547 / 55.2 | asphere |
| 9 | 3.919 | 1.55 | 1.80518 / 25.4 |  |
| 10 | 196.321 | d10 | air |  |
| 11 | infinity | 0.85 | air | stop (our reading, see the notes) |
| 12 | 5.672 | 2.95 | 1.60602 / 57.7 | asphere |
| 13 | -10.236 | 0.1 | air | asphere |
| 14 | 12.191 | 1.4 | 1.60602 / 57.7 |  |
| 15 | -17.726 | 0.15 | air |  |
| 16 | -60.12 | 0.5 | 1.84666 / 23.9 |  |
| 17 | 5.153 | d17 | air |  |
| 18 | 6.622 | 2 | 1.51450 / 63.1 | asphere |
| 19 | -49.849 | d19 | air |  |
| 20 | infinity | 3.6 | 1.51633 / 64.1 | filter and cover plate |
| 21 | infinity | 1.017112 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 8 | 0.47044 | 4.34804E-04 | -1.09083E-04 |
| 12 | -0.920354 | -6.28786E-04 | 2.54991E-06 |
| 13 | -5.77603 | -5.9556E-06 | -7.77893E-07 |
| 18 | 1.12457 | -6.85352E-04 | -6.15819E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.755 | mm | 0.015 | printed | table of the variable distances |
| f_2 | focal length | position 2 | 16.246 | mm | 0.065 | printed | table of the variable distances |
| f_3 | focal length | position 3 | 35.248 | mm | 0.141 | printed | table of the variable distances |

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
- The sixth-order term of surface 12 (11 in the patent) is printed as -2.54991 x 10^-6. With the
  plus sign the spots are less than half as large (0.017 instead of 0.039 mm on average), as in the
  fifth example, where it is +8.76 x 10^-6. The minus sign is taken for a misprint.
- The table was read by an AI from the text of the patent and traced before it was taken.
