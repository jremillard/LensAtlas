# Four-element f-theta scan lens, F/21, example V

- lens: US5682258A/example-5
- source: US5682258A
- example: Example V, Table V, in text.md
- type: laser scanning lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- f_number: 21
- half_field_deg: 22.4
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
- Half field: 22.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 11.86 | air | stop, turning mirror (polygon) |
| 2 | -13.931 | 2.083 | 1.77861 |  |
| 3 | -13.001 | 2.366 | air |  |
| 4 | -13.503 | 1.366 | 1.69426 |  |
| 5 | 689.93 | 3.399 | 1.51509 | cemented face |
| 6 | -21.826 | 0.078 | air |  |
| 7 | -170.442 | 2.934 | 1.77816 |  |
| 8 | -28.456 | 122.956 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.6 | printed | Table V |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Space 4 is printed as 0.0 and both radii as -689.93 in the table and as 689.93 in the claims, so
  the second and third lens are cemented and share a face. Only the positive value gives the printed
  focal length of 100 mm (the other one 95.6) and the printed focal lengths of the second and third
  lens.
- Stop: the turning mirror, 11.86 mm in front of the lens (printed as Do), drawn unfolded.
- The table was read by an AI from the text of the patent and traced before it was taken.
