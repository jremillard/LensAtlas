# Scanner reading lens, 6 elements, 43 mm, f/3

- lens: US5311364A/example-57
- source: US5311364A
- example: Example 57, table in text.md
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
color errors. Two of the ten surfaces are aspheric. The patent has 90 examples of the same form with
different aspheric surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 414.043 from surface 1.
- Stop: 4.8765 behind surface 5, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.476 | 6.657 | 1.816 / 46.6 | element 1 |
| 2 | 136.781 | 1.981 | 1.79302 / 25.45 | element 2 |
| 3 | 39.624 | 0.1 | air |  |
| 4 | 15.943 | 2.876 | 1.847 / 23.9 | element 3, asphere |
| 5 | 10.819 | 9.753 | air |  |
| 6 | -10.645 | 2.292 | 1.847 / 23.9 | element 4, asphere |
| 7 | -14.515 | 0.1 | air |  |
| 8 | -86.3 | 1.526 | 1.79578 / 25.36 | element 5 |
| 9 | 85.752 | 4.882 | 1.835 / 42.7 | element 6 |
| 10 | -20.658 | 28.786 | air |  |
| 11 | infinity | 0.7 | 1.51633 / 64.15 | cover glass of the sensor |
| 12 | infinity | 1.096416 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.045443 | -3.56915E-06 | -1.26981E-08 | 1.63937E-10 | -3.04759E-12 |
| 6 | 0.002306 | -8.61933E-06 | 5.71006E-08 | -2.89816E-09 | 3.14123E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 43 | mm | 0.172 | printed | Example 57 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is calculated from the printed magnification, 0.1102 (reduced, upside down).
  The distance of the image behind the cover glass is not printed.
- The text puts the aperture stop between the third and the fourth lens, that is between surfaces 5
  and 6, without a number. The middle of the space is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
