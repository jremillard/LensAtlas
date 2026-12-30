# Four-element f-theta scan lens, F/21, example II

- lens: US5682258A/example-2
- source: US5682258A
- example: Example II, Table II, in text.md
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
| 1 | infinity | 11.506 | air | stop, turning mirror (polygon) |
| 2 | -15.147 | 2.041 | 1.77861 |  |
| 3 | -13.534 | 2.09 | air |  |
| 4 | -13.471 | 1.497 | 1.75606 |  |
| 5 | -171.501 | 0.238 | air |  |
| 6 | -95.355 | 2.993 | 1.51509 |  |
| 7 | -21.966 | 0.068 | air |  |
| 8 | -222.199 | 3.81 | 1.77861 |  |
| 9 | -26.868 | 125.4202 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.6 | printed | Table II |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the turning mirror, 11.506 mm in front of the lens (printed as Do), drawn unfolded.
- The table was read by an AI from the text of the patent and traced before it was taken.
