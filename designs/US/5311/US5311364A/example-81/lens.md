# Scanner reading lens, 6 elements, 43 mm, f/3

- lens: US5311364A/example-81
- source: US5311364A
- example: Example 81, table in text.md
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

- Object at a distance of 411.227 from surface 1.
- Stop: 5.0855 behind surface 5, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.094 | 7.03 | 1.816 / 46.6 | element 1 |
| 2 | 112.988 | 2.143 | 1.84383 / 23.98 | element 2 |
| 3 | 34.773 | 0.365 | air |  |
| 4 | 13.451 | 2.327 | 1.847 / 23.9 | element 3 |
| 5 | 9.97 | 10.171 | air | asphere |
| 6 | -8.765 | 1.887 | 1.83693 / 24.16 | element 4 |
| 7 | -11.218 | 0.381 | air |  |
| 8 | -86.648 | 2.185 | 1.83795 / 24.13 | element 5 |
| 9 | 132.868 | 5.528 | 1.81834 / 46.07 | element 6 |
| 10 | -20.548 | 27.535 | air | asphere |
| 11 | infinity | 0.7 | 1.51633 / 64.15 | cover glass of the sensor |
| 12 | infinity | 1.156146 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0.003293 | 1.16906E-06 | -1.54676E-08 | -4.61742E-10 | 7.43398E-12 |
| 10 | -0.00791 | 3.68268E-07 | -9.54707E-10 | -2.60274E-12 | -9.36492E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 43 | mm | 0.172 | printed | Example 81 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is calculated from the printed magnification, 0.1102 (reduced, upside down).
  The distance of the image behind the cover glass is not printed.
- The text puts the aperture stop between the third and the fourth lens, that is between surfaces 5
  and 6, without a number. The middle of the space is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
