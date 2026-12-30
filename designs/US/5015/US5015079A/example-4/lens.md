# Copying lens, 100 mm, F/6.5, 28 degrees, four single lenses

- lens: US5015079A/example-4
- source: US5015079A
- example: Example 4, in text.md
- type: copying lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 6.5
- half_field_deg: 28
- magnification: -1
- wavelength_um: 0.5876
- reading: AI

## Description

A simple wide-angle lens for copying machines, by Asahi Kogaku. Four hollow-bent single lenses stand
exactly symmetrically about the stop. It copies from 0.64 to 1.42 times. The table is scaled to a
focal length of 100 mm. From the patent "Copying lens system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 174.799 from surface 1.
- Stop: 8.49 behind surface 4, the middle of the space.
- F-number 6.5 (focal length divided by entrance pupil diameter).
- Half field: 28 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.129 | 8.57 | 1.51633 / 64.1 |  |
| 2 | 33.243 | 1.13 | air |  |
| 3 | 14.203 | 1.77 | 1.80518 / 25.4 |  |
| 4 | 11.518 | 16.98 | air |  |
| 5 | -11.518 | 1.77 | 1.80518 / 25.4 |  |
| 6 | -14.203 | 1.13 | air |  |
| 7 | -33.243 | 8.57 | 1.51633 / 64.1 |  |
| 8 | -19.129 | 174.799 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text puts the diaphragm in the center of the symmetric lens. The table doesn't give its
  place.
- Field: the patent prints 28 to 22 degrees. The larger angle is used.
- The object and image distances are not printed. They are calculated for a magnification of -1.
- The table was read by an AI from the text of the patent and traced before it was taken.
