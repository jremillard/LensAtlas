# Copying lens, 1:1, 100 mm, F/8, four single lenses

- lens: US5506729A/table-7
- source: US5506729A
- example: Table VII, in text.md
- type: copying lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 8.0
- half_field_deg: 21.4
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

- Object at a distance of 192.749 from surface 1.
- Stop: 1.2995 behind surface 4, the middle of the space.
- F-number 8 (focal length divided by entrance pupil diameter).
- Half field: 21.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.912 | 5.044 | 1.60311 / 60.7 |  |
| 2 | -55.789 | 1.136 | air |  |
| 3 | -36.805 | 1.083 | 1.53172 / 48.9 |  |
| 4 | 33.792 | 2.599 | air |  |
| 5 | -33.792 | 1.083 | 1.53172 / 48.9 |  |
| 6 | 36.805 | 1.136 | air |  |
| 7 | 55.789 | 5.044 | 1.60311 / 60.7 |  |
| 8 | -26.912 | 192.749 | air |  |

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
