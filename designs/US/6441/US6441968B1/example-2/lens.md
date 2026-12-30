# Zoom lens for a video camera, f = 3.755 to 35.24 mm

- lens: US6441968B1/example-2
- source: US6441968B1
- example: Second example, Tables 4 to 6
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.755 to 35.24
- f_number: 1.87 to 2.86
- half_field_deg: 3.315 to 30.455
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
| 1 | 3.755 | 1.87 | 30.455 | 0.5 | 9.187 | 5.093 | 1 |
| 2 | 16.331 | 2.34 | 6.245 | 6.827 | 2.86 | 1.68 | 4.413 |
| 3 | 35.24 | 2.86 | 3.315 | 8.892 | 0.795 | 5.093 | 1 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.925 | 0.65 | 1.80518 / 25.5 |  |
| 2 | 13.288 | 4.3 | 1.60311 / 60.7 |  |
| 3 | -54.773 | 0.15 | air |  |
| 4 | 10.67 | 2.25 | 1.69680 / 55.5 |  |
| 5 | 29.63 | d5 | air |  |
| 6 | 29.63 | 0.5 | 1.77250 / 49.6 |  |
| 7 | 3.425 | 1.75 | air |  |
| 8 | -4.944 | 0.55 | 1.66547 / 55.2 | asphere |
| 9 | 3.893 | 1.55 | 1.80518 / 25.4 |  |
| 10 | 2045.699 | d10 | air |  |
| 11 | infinity | 0.85 | air | stop (our reading, see the notes) |
| 12 | 5.194 | 2.9 | 1.60602 / 57.7 | asphere |
| 13 | -8.915 | 0.1 | air | asphere |
| 14 | 10.666 | 1.4 | 1.60602 / 64.1 |  |
| 15 | 67.732 | 0.5 | 1.84666 / 23.9 |  |
| 16 | 4.616 | d16 | air |  |
| 17 | 6.474 | 2 | 1.51450 / 63.1 | asphere |
| 18 | -40.102 | d18 | air |  |
| 19 | infinity | 3.6 | 1.51633 / 64.1 | filter and cover plate |
| 20 | infinity | 1.025193 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 8 | 0.0566822 | 1.16326E-05 | -1.41314E-05 |
| 12 | -0.938829 | -5.26277E-04 | -1.81524E-06 |
| 13 | -5.23097 | -1.07785E-04 | -3.52919E-06 |
| 17 | 0.962758 | -7.43726E-04 | -4.91031E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.755 | mm | 0.015 | printed | table of the variable distances |
| f_2 | focal length | position 2 | 16.331 | mm | 0.0653 | printed | table of the variable distances |
| f_3 | focal length | position 3 | 35.24 | mm | 0.141 | printed | table of the variable distances |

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
- The table was read by an AI from the text of the patent and traced before it was taken.
