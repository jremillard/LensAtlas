# Cinema projection lens, 60 mm, F/1.9, seven single lenses, for a curved film

- lens: US6795255B2/table-2
- source: US6795255B2
- example: Table 2 (claim 3), in text.md
- type: projection lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 60
- f_number: 1.9
- half_field_deg: 13.2
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for film projectors in cinemas, by Isco of Göttingen. It has no cemented lenses, so the
strong light of the lamp can't damage any cement. Its pupil lies where the lamp mirror sends most of
its light. It is made for film that bulges in the heat of the lamp. From the patent "Projection
objective".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.1 behind surface 4, the middle of the space.
- F-number 1.9 (focal length divided by entrance pupil diameter).
- Half field: 13.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.583 | 6.215 | 1.68893 / 31.06 |  |
| 2 | -75.475 | 0.8 | air |  |
| 3 | -55.307 | 2.765 | 1.71736 / 29.50 |  |
| 4 | -656.958 | 0.2 | air |  |
| 5 | 28.998 | 6.912 | 1.64000 / 60.05 |  |
| 6 | -120.159 | 0.2 | air |  |
| 7 | -608.478 | 6.617 | 1.67270 / 32.09 |  |
| 8 | 19.868 | 12.062 | air |  |
| 9 | -17.785 | 2.556 | 1.71736 / 29.50 |  |
| 10 | 149.747 | 1 | air |  |
| 11 | -184.302 | 6.195 | 1.70000 / 48.06 |  |
| 12 | -25.205 | 0.1 | air |  |
| 13 | 64.146 | 9.399 | 1.70000 / 48.06 |  |
| 14 | -47.864 | 35.569 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 60 | mm | 0.24 | printed | table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table runs from the screen to the film. It prints each thickness and glass in the row of the
  surface behind it.
- The picture side is curved: the text says "curved object field" and gives no radius. The picture
  here is flat.
- Stop: the text puts the diaphragm between lenses 2 and 3. Seen from the film it then appears 166
  mm away (calculated within 1 mm), as the text prints for the pupil (LEP = 166 mm).
- The table was read by an AI from the text of the patent and traced before it was taken.
