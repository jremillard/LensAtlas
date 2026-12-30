# Scanner reading lens, 6 elements, 43 mm, f/3

- lens: US5311364A/example-26
- source: US5311364A
- example: Example 26, table in text.md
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

- Object at a distance of 411.851 from surface 1.
- Stop: 4.875 behind surface 5, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.82 | 6.604 | 1.72916 / 54.68 | element 1, asphere |
| 2 | 110.237 | 3.482 | 1.78472 / 25.71 | element 2 |
| 3 | 44.391 | 0.1 | air | asphere |
| 4 | 15.208 | 3.102 | 1.84666 / 23.89 | element 3 |
| 5 | 10.405 | 9.75 | air |  |
| 6 | -8.494 | 2.539 | 1.74077 / 27.79 | element 4 |
| 7 | -11.316 | 0.1 | air |  |
| 8 | -121.248 | 1 | 1.68893 / 31.08 | element 5 |
| 9 | 64.404 | 5.547 | 1.72916 / 54.68 | element 6 |
| 10 | -20.306 | 26.487 | air |  |
| 11 | infinity | 0.7 | 1.51633 / 64.15 | cover glass of the sensor |
| 12 | infinity | 1.02814 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.020553 | -1.11466E-06 | 3.22682E-09 | -1.15008E-11 | -3.70485E-13 |
| 3 | 0.452788 | 1.16338E-06 | -1.80592E-08 | -2.71303E-10 | 3.66208E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 43 | mm | 0.172 | printed | Example 26 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is calculated from the printed magnification, 0.1102 (reduced, upside down).
  The distance of the image behind the cover glass is not printed.
- The text puts the aperture stop between the third and the fourth lens, that is between surfaces 5
  and 6, without a number. The middle of the space is used.
- The table marks only surface 3 as an asphere, but the terms of surfaces 1 and 3 are printed below
  it, as in examples 25 and 27.
- The table was read by an AI from the text of the patent and traced before it was taken.
