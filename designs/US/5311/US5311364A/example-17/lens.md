# Scanner reading lens, 6 elements, 43 mm, f/3

- lens: US5311364A/example-17
- source: US5311364A
- example: Example 17, table in text.md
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

- Object at a distance of 412.83 from surface 1.
- Stop: 5.0625 behind surface 5, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.625 | 5.916 | 1.72916 / 54.68 | element 1 |
| 2 | 103.746 | 2.123 | 1.78472 / 25.71 | element 2 |
| 3 | 40.025 | 0.1 | air |  |
| 4 | 13.794 | 3.055 | 1.84666 / 23.89 | element 3 |
| 5 | 10.01 | 10.125 | air |  |
| 6 | -9.014 | 2.641 | 1.74077 / 27.79 | element 4 |
| 7 | -12.252 | 0.1 | air | asphere |
| 8 | -104.401 | 1 | 1.68893 / 31.08 | element 5 |
| 9 | 80.976 | 5.46 | 1.72916 / 54.68 | element 6 |
| 10 | -20.133 | 28.084 | air |  |
| 11 | infinity | 0.7 | 1.51633 / 64.15 | cover glass of the sensor |
| 12 | infinity | 1.129157 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -0.006228 | 4.73538E-06 | -3.6907E-08 | 6.3968E-10 | -5.49358E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 43 | mm | 0.172 | printed | Example 17 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is calculated from the printed magnification, 0.1102 (reduced, upside down).
  The distance of the image behind the cover glass is not printed.
- The text puts the aperture stop between the third and the fourth lens, that is between surfaces 5
  and 6, without a number. The middle of the space is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
