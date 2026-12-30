# Magnifying endoscope objective, 10 elements, 1.787 to 2.336 mm, f/5.87 to 7.66

- lens: US7499226B2/embodiment-4
- source: US7499226B2
- example: Embodiment 4, in text.md
- type: endoscope objective
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 1.787 to 2.336
- f_number: 5.87 to 7.66
- half_field_deg: 66.5
- wavelength_um: 0.5876
- reading: AI

## Description

A magnifying endoscope objective by Olympus Medical Systems Corp. from the patent "Magnifying
optical system for endoscope". It has 10 elements with spherical surfaces only. The focal length is
1.787 to 2.336 mm at f/5.87 to 7.66, with a half field of 66.5 degrees. It changes from the usual
view to a magnified view of a near object by moving one lens group. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | d10 | d14 |
|---|---|---|---|---|---|---|
| 1 | 1.787 | 5.87 | 66.5 | 20 | 0.15 | 2.57 |
| 2 | 2.336 | 6.87 | not given | 2 | 1.47 | 1.26 |
| 3 | 2.157 | 7.66 | not given | 0.88 | 2.53 | 0.2 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.36 | 1.883 / 40.78 | element 1 |
| 2 | 1.318 | 0.73 | air |  |
| 3 | infinity | 0.62 | 1.514 / 75 | plane plate |
| 4 | infinity | 0.47 | air |  |
| 5 | 7.097 | 1.69 | 1.48749 / 70.23 | element 2 |
| 6 | -1.911 | 0.24 | 1.84666 / 23.78 | element 3 |
| 7 | -2.14 | 0.02 | air |  |
| 8 | 4.116 | 0.82 | 1.64 / 60.08 | element 4 |
| 9 | -2.181 | 0.12 | 2.0033 / 28.27 | element 5 |
| 10 | -5.343 | d10 | air |  |
| 11 | infinity | 0.02 | air | stop |
| 12 | -5.181 | 0.19 | 1.603 / 65.44 | element 6 |
| 13 | 1.143 | 0.24 | 1.68893 / 31.07 | element 7 |
| 14 | 2.182 | d14 | air |  |
| 15 | 6.99 | 1 | 1.48749 / 70.23 | element 8 |
| 16 | -3.748 | 0.12 | air |  |
| 17 | 3.54 | 1.16 | 1.497 / 81.54 | element 9 |
| 18 | -5.952 | 0.22 | air |  |
| 19 | -4.732 | 0.42 | 1.92286 / 18.9 | element 10 |
| 20 | -90.467 | 1.55 | air |  |
| 21 | infinity | 0.4 | 1.52287 / 59.89 | plane plate |
| 22 | infinity | 1.35 | air |  |
| 23 | infinity | 1.2 | 1.51633 / 64.14 | plane plate |
| 24 | infinity | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.787 | mm | 0.013 | printed | data of embodiment 4 in text.md |
| f_2 | focal length | position 2 | 2.336 | mm | 0.013 | printed | data of embodiment 4 in text.md |
| f_3 | focal length | position 3 | 2.157 | mm | 0.013 | printed | data of embodiment 4 in text.md |
| magnification_3 | lateral magnification | position 3 | -1.73 |  | 0.0173 | printed | data of embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent says that the indices are for the e line, but they are the catalogue values of the
  glasses at the d line (1.51633 / 64.14, 1.883 / 40.78). So the lens is entered at the d line.
- The image lies on the back of the last glass plate.
- The table was read by an AI from the text of the patent and traced before it was taken.
