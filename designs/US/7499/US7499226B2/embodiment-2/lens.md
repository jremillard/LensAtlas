# Magnifying endoscope objective, 9 elements, 1.733 to 1.842 mm, f/7.16 to 7.04

- lens: US7499226B2/embodiment-2
- source: US7499226B2
- example: Embodiment 2, in text.md
- type: endoscope objective
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 1.733 to 1.842
- f_number: 7.16 to 7.04
- half_field_deg: 65.5
- wavelength_um: 0.5876
- reading: AI

## Description

A magnifying endoscope objective by Olympus Medical Systems Corp. from the patent "Magnifying
optical system for endoscope". It has 9 elements with spherical surfaces only. The focal length is
1.733 to 1.842 mm at f/7.16 to 7.04, with a half field of 65.5 degrees. It changes from the usual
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
| 1 | 1.733 | 7.16 | 65.5 | 18 | 0.16 | 2.25 |
| 2 | 1.834 | 7.1 | not given | 3.38 | 0.79 | 1.61 |
| 3 | 1.842 | 7.04 | not given | 1.8 | 1.34 | 1.07 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.36 | 1.883 / 40.78 | element 1 |
| 2 | 1.246 | 0.73 | air |  |
| 3 | infinity | 0.62 | 1.514 / 75 | plane plate |
| 4 | infinity | 0.5 | 1.52287 / 59.89 | plane plate |
| 5 | infinity | 0.57 | air |  |
| 6 | 31.448 | 0.88 | 1.48749 / 70.23 | element 2 |
| 7 | -2.017 | 0.05 | air |  |
| 8 | 3.576 | 1.2 | 1.48749 / 70.23 | element 3 |
| 9 | -1.879 | 0.24 | 1.84666 / 23.78 | element 4 |
| 10 | -3.339 | d10 | air |  |
| 11 | infinity | 0.02 | air | stop |
| 12 | infinity | 0.28 | 1.48749 / 70.23 | element 5 |
| 13 | 1.678 | 0.52 | 1.84666 / 23.78 | element 6 |
| 14 | 1.703 | d14 | air |  |
| 15 | 19.018 | 1.29 | 1.48749 / 70.23 | element 7 |
| 16 | -2.749 | 0.02 | air |  |
| 17 | 2.793 | 1.22 | 1.60311 / 60.64 | element 8 |
| 18 | -9.649 | 0.42 | 1.92286 / 18.9 | element 9 |
| 19 | 4.696 | 0.87 | air |  |
| 20 | infinity | 1.6 | 1.51633 / 64.14 | plane plate |
| 21 | infinity | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.733 | mm | 0.01 | printed | data of embodiment 2 in text.md |
| f_2 | focal length | position 2 | 1.834 | mm | 0.01 | printed | data of embodiment 2 in text.md |
| f_3 | focal length | position 3 | 1.842 | mm | 0.01 | printed | data of embodiment 2 in text.md |
| magnification_3 | lateral magnification | position 3 | -0.71 |  | 0.012 | printed | data of embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent says that the indices are for the e line, but they are the catalogue values of the
  glasses at the d line (1.51633 / 64.14, 1.883 / 40.78). So the lens is entered at the d line.
- The image lies on the back of the last glass plate.
- The table was read by an AI from the text of the patent and traced before it was taken.
