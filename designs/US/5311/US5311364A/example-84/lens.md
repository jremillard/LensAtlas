# Scanner reading lens, 6 elements, 43 mm, f/3

- lens: US5311364A/example-84
- source: US5311364A
- example: Example 84, table in text.md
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

- Object at a distance of 409.147 from surface 1.
- Stop: 5.1345 behind surface 5, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.154 | 6.809 | 1.816 / 46.6 | element 1 |
| 2 | 142.983 | 1.986 | 1.83321 / 24.26 | element 2 |
| 3 | 38.918 | 0.1 | air |  |
| 4 | 13.585 | 2.715 | 1.847 / 23.9 | element 3 |
| 5 | 9.929 | 10.269 | air |  |
| 6 | -10.626 | 2.446 | 1.847 / 23.9 | element 4 |
| 7 | -14.966 | 0.1 | air | asphere |
| 8 | -100.48 | 2.242 | 1.79016 / 25.54 | element 5, asphere |
| 9 | 118.795 | 5.573 | 1.81963 / 45.79 | element 6 |
| 10 | -20.103 | 29.564 | air |  |
| 11 | infinity | 0.7 | 1.51633 / 64.15 | cover glass of the sensor |
| 12 | infinity | 0.04208041 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -0.030037 | 8.6279E-06 | -4.95073E-08 | 2.57278E-10 | -2.2613E-12 |
| 8 | 4.422731 | -7.6797E-07 | -1.47281E-08 | -1.34642E-10 | 1.0502E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 43 | mm | 0.172 | printed | Example 84 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is calculated from the printed magnification, 0.1102 (reduced, upside down).
  The distance of the image behind the cover glass is not printed.
- The text puts the aperture stop between the third and the fourth lens, that is between surfaces 5
  and 6, without a number. The middle of the space is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
