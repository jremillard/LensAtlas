# Copying lens, 1:1, 100 mm, F/10, four single lenses

- lens: US5506729A/table-6
- source: US5506729A
- example: Table VI, in text.md
- type: copying lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 10.0
- half_field_deg: 20.7
- magnification: -1
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for copying machines, by Fuji Photo Optical. Four single lenses stand symmetrically about the
stop, a positive and a negative one on each side. No glass is cemented. From the patent "Copy lens".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 194.594 from surface 1.
- Stop: 1.5045 behind surface 4, the middle of the space.
- F-number 10 (focal length divided by entrance pupil diameter).
- Half field: 20.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.404 | 2.234 | 1.62299 / 58.1 |  |
| 2 | -75.154 | 1.37 | air |  |
| 3 | -39.957 | 0.846 | 1.54072 / 47.2 |  |
| 4 | 29.389 | 3.009 | air |  |
| 5 | -29.389 | 0.846 | 1.54072 / 47.2 |  |
| 6 | 39.957 | 1.37 | air |  |
| 7 | 75.154 | 2.234 | 1.62299 / 58.1 |  |
| 8 | -23.404 | 194.594 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | below the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object and image distances are not printed. They are calculated for a magnification of -1, for
  which a symmetric lens like this is made.
- Stop: the text says that the four lenses stand symmetrically about the aperture, two on each
  side.
- The table was read by an AI from the text of the patent and traced before it was taken.
