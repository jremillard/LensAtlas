# Scanner reading lens, 6 elements, 43 mm, f/3

- lens: US5311364A/example-46
- source: US5311364A
- example: Example 46, table in text.md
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

- Object at a distance of 410.697 from surface 1.
- Stop: 4.9735 behind surface 5, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.938 | 7.512 | 1.816 / 46.62 | element 1 |
| 2 | 90.981 | 2.975 | 1.84666 / 23.89 | element 2 |
| 3 | 39.535 | 0.1 | air | asphere |
| 4 | 17.819 | 2.734 | 1.84666 / 23.89 | element 3 |
| 5 | 11.44 | 9.947 | air | asphere |
| 6 | -8.743 | 2.043 | 1.84666 / 23.89 | element 4 |
| 7 | -11.192 | 0.1 | air |  |
| 8 | -110.116 | 2.322 | 1.84666 / 23.89 | element 5 |
| 9 | 121.095 | 5.382 | 1.816 / 46.62 | element 6 |
| 10 | -20.874 | 26.639 | air |  |
| 11 | infinity | 0.7 | 1.51633 / 64.15 | cover glass of the sensor |
| 12 | infinity | 1.026313 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0.014692 | 5.41435E-08 | 1.3438E-09 | 2.26825E-10 | -5.76743E-13 |
| 5 | 0.054226 | 1.13197E-05 | 4.32462E-08 | 8.48211E-10 | -6.32821E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 43 | mm | 0.172 | printed | Example 46 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is calculated from the printed magnification, 0.1102 (reduced, upside down).
  The distance of the image behind the cover glass is not printed.
- The text puts the aperture stop between the third and the fourth lens, that is between surfaces 5
  and 6, without a number. The middle of the space is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
