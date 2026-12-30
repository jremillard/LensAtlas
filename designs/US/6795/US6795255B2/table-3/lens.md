# Cinema projection lens, 60 mm, F/1.9, seven single lenses, for a flat film

- lens: US6795255B2/table-3
- source: US6795255B2
- example: Table 3 (claim 4), in text.md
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
its light. It is made for film that lies flat. From the patent "Projection objective".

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
| 1 | 58.672 | 6.436 | 1.68893 / 31.06 |  |
| 2 | -69.023 | 0.8 | air |  |
| 3 | -52.519 | 2.892 | 1.71736 / 29.50 |  |
| 4 | -2339.829 | 0.2 | air |  |
| 5 | 25.774 | 7.955 | 1.64000 / 60.05 |  |
| 6 | -140.168 | 0.2 | air |  |
| 7 | 738.395 | 4 | 1.67270 / 32.09 |  |
| 8 | 18.251 | 12.868 | air |  |
| 9 | -16.267 | 3 | 1.71736 / 29.50 |  |
| 10 | 112.132 | 1.3 | air |  |
| 11 | -188.336 | 5.849 | 1.70000 / 48.06 |  |
| 12 | -24.858 | 0.1 | air |  |
| 13 | 70.379 | 8.858 | 1.70000 / 48.06 |  |
| 14 | -40.309 | 36.617 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 60 | mm | 0.24 | printed | table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table runs from the screen to the film. It prints each thickness and glass in the row of the
  surface behind it.
- Stop: the text puts the diaphragm between lenses 2 and 3. Seen from the film it then appears 199
  mm away (calculated within 1 mm), as the text prints for the pupil (LEP = 199 mm).
- The table was read by an AI from the text of the patent and traced before it was taken.
