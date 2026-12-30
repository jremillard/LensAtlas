# Scanner reading lens, 6 elements, 43 mm, f/3

- lens: US5311364A/example-87
- source: US5311364A
- example: Example 87, table in text.md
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

- Object at a distance of 411.016 from surface 1.
- Stop: 5.2095 behind surface 5, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.18 | 6.765 | 1.816 / 46.6 | element 1 |
| 2 | 133.962 | 1.892 | 1.83899 / 24.11 | element 2 |
| 3 | 38.742 | 0.1 | air |  |
| 4 | 13.778 | 2.746 | 1.847 / 23.9 | element 3 |
| 5 | 10.067 | 10.419 | air |  |
| 6 | -10.154 | 2.209 | 1.847 / 23.9 | element 4 |
| 7 | -13.859 | 0.1 | air |  |
| 8 | -93.882 | 2.191 | 1.78937 / 25.57 | element 5, asphere |
| 9 | 95.067 | 5.388 | 1.82274 / 45.19 | element 6 |
| 10 | -20.316 | 28.699 | air | asphere |
| 11 | infinity | 0.7 | 1.51633 / 64.15 | cover glass of the sensor |
| 12 | infinity | 1.119227 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 10.542519 | -2.08168E-06 | 5.05388E-09 | 6.92412E-12 | 8.64832E-13 |
| 10 | -0.03396 | 1.98952E-06 | -1.33608E-08 | 8.78627E-12 | 4.08485E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 43 | mm | 0.172 | printed | Example 87 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is calculated from the printed magnification, 0.1102 (reduced, upside down).
  The distance of the image behind the cover glass is not printed.
- The text puts the aperture stop between the third and the fourth lens, that is between surfaces 5
  and 6, without a number. The middle of the space is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
