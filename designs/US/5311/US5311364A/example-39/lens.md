# Scanner reading lens, 6 elements, 43 mm, f/3

- lens: US5311364A/example-39
- source: US5311364A
- example: Example 39, table in text.md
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

- Object at a distance of 413.562 from surface 1.
- Stop: 5.3665 behind surface 5, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.36 | 5.651 | 1.81079 / 46.6 | element 1, asphere |
| 2 | 157.986 | 1.739 | 1.76552 / 26.1 | element 2 |
| 3 | 40.478 | 0.1 | air |  |
| 4 | 16.379 | 3.293 | 1.83683 / 23.9 | element 3 |
| 5 | 10.905 | 10.733 | air |  |
| 6 | -10.208 | 2.352 | 1.83683 / 23.9 | element 4 |
| 7 | -14.045 | 0.1 | air | asphere |
| 8 | -89.681 | 1 | 1.80774 / 24.7 | element 5 |
| 9 | 96.139 | 4.999 | 1.82891 / 42.76 | element 6 |
| 10 | -20.317 | 28.779 | air |  |
| 11 | infinity | 0.7 | 1.51633 / 64.15 | cover glass of the sensor |
| 12 | infinity | 1.076605 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.029247 | -1.17034E-06 | 2.88618E-10 | -2.06262E-11 | 1.4384E-15 |
| 7 | -0.015128 | 6.1667E-06 | -5.49297E-08 | 1.30015E-09 | -5.67732E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 43 | mm | 0.172 | printed | Example 39 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is calculated from the printed magnification, 0.1102 (reduced, upside down).
  The distance of the image behind the cover glass is not printed.
- The text puts the aperture stop between the third and the fourth lens, that is between surfaces 5
  and 6, without a number. The middle of the space is used.
- A6 of surface 7 is printed as 5.49297e-08; -5.49297e-08 is used. With the printed sign the light
  is several times more blurred, and the terms A4 to A10 of this surface change their sign from one
  to the next in examples 37 and 38 as well.
- The table was read by an AI from the text of the patent and traced before it was taken.
