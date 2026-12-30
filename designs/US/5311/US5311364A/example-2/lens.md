# Scanner reading lens, 6 elements, 43 mm, f/3

- lens: US5311364A/example-2
- source: US5311364A
- example: Example 2, table in text.md
- type: reproduction lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 43
- f_number: 3
- half_field_deg: 20
- magnification: -0.1102
- wavelength_um: 0.5876
- reading: AI

## Description

A lens by Ricoh for flatbed scanners, fax machines and digital copiers. It makes a picture of a line
of the original, about nine times smaller, on a row of tiny sensor pixels of 7 µm. The form is a
Topogon, two strongly bent thin lenses around the stop, with a cemented pair on each side against
color errors. One of the ten surfaces is aspheric. The patent has 90 examples of the same form with
different aspheric surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 411.157 from surface 1.
- Stop: 5.224 behind surface 5, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.232 | 7.309 | 1.816 / 46.62 | element 1, asphere |
| 2 | 108.363 | 2.582 | 1.84666 / 23.89 | element 2 |
| 3 | 36.718 | 0.1 | air |  |
| 4 | 14.167 | 2.389 | 1.84666 / 23.89 | element 3 |
| 5 | 10.178 | 10.448 | air |  |
| 6 | -8.602 | 1.957 | 1.84666 / 23.89 | element 4 |
| 7 | -10.985 | 0.1 | air |  |
| 8 | -87.915 | 2.042 | 1.84666 / 23.89 | element 5 |
| 9 | 165.458 | 5.388 | 1.816 / 46.62 | element 6 |
| 10 | -20.37 | 27.26 | air |  |
| 11 | infinity | 0.7 | 1.51633 / 64.15 | cover glass of the sensor |
| 12 | infinity | 1.020218 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.014618 | -7.59464E-07 | 1.11388E-09 | -4.3634E-12 | -5.21945E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 43 | mm | 0.172 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is calculated from the printed magnification, 0.1102 (reduced, upside down).
  The distance of the image behind the cover glass is not printed.
- The text puts the aperture stop between the third and the fourth lens, that is between surfaces 5
  and 6, without a number. The middle of the space is used.
- The thicknesses of the front and the rear half are exchanged in the printed table: it lists 1.957,
  0.1, 2.042, 5.388 for d1 to d4 and 7.309, 2.582, 0.1, 2.389 for d6 to d9. Put back in order, as in
  the other 89 examples, the printed focal length follows and the light on the axis is sharp.
- The table was read by an AI from the text of the patent and traced before it was taken.
