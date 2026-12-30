# Copying lens, 1:1, 100 mm, F/8, four single lenses

- lens: US5506729A/table-3
- source: US5506729A
- example: Table III, in text.md
- type: copying lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 8.0
- half_field_deg: 19.5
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

- Object at a distance of 193.203 from surface 1.
- Stop: 1.202 behind surface 4, the middle of the space.
- F-number 8 (focal length divided by entrance pupil diameter).
- Half field: 19.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.574 | 3.945 | 1.62299 / 58.1 |  |
| 2 | -57.47 | 1.107 | air |  |
| 3 | -38.161 | 1.813 | 1.54072 / 47.2 |  |
| 4 | 31.521 | 2.404 | air |  |
| 5 | -31.521 | 1.813 | 1.54072 / 47.2 |  |
| 6 | 38.161 | 1.107 | air |  |
| 7 | 57.47 | 3.945 | 1.62299 / 58.1 |  |
| 8 | -26.574 | 193.203 | air |  |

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
- The patent prints R8 = -27.810, the value of table II. The lens is symmetric, and R1/R2 = -0.462
  below the table fits R1 = 26.574, so R8 = -26.574. Only this gives the printed focal length.
- Stop: the text says that the four lenses stand symmetrically about the aperture, two on each
  side.
- The table was read by an AI from the text of the patent and traced before it was taken.
