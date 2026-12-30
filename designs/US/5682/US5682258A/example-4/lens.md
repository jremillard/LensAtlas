# Four-element f-theta scan lens, F/21, example IV

- lens: US5682258A/example-4
- source: US5682258A
- example: Example IV, Table IV, in text.md
- type: laser scanning lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- f_number: 21
- half_field_deg: 23.6
- wavelength_um: 0.6328
- reading: AI

## Description

A lens by Fuji Photo Optical for a laser printer. A turning mirror sweeps the beam of a red
helium-neon laser, and four round lenses focus it on a flat line and make the spot move evenly. The
table is scaled to a focal length of 100 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 632.8 nm.

## System

- Object at infinity.
- Stop: surface 1.
- F-number 21 (focal length divided by entrance pupil diameter).
- Half field: 23.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 10.91 | air | stop, turning mirror (polygon) |
| 2 | -16.249 | 2.196 | 1.61824 |  |
| 3 | -14.524 | 2.835 | air |  |
| 4 | -14.721 | 2.175 | 1.63604 |  |
| 5 | -253.662 | 0.544 | air |  |
| 6 | -73.844 | 3.435 | 1.61824 |  |
| 7 | -26.14 | 0.116 | air |  |
| 8 | 1277.93 | 4.082 | 1.61824 |  |
| 9 | -29.963 | 123.7618 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.6 | printed | Table IV |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Radius 7 is printed as -1277.93 in the table and as 1277.93 in the claims. Only the positive value
  gives the printed focal length of 100 mm (the other one 112) and the printed focal length of the
  fourth lens.
- Stop: the turning mirror, 10.91 mm in front of the lens (printed as Do), drawn unfolded.
- The table was read by an AI from the text of the patent and traced before it was taken.
