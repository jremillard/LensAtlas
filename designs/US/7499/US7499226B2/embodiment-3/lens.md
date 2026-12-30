# Magnifying endoscope objective, 7 elements, 1.48 to 1.825 mm, f/9.1 to 9.1

- lens: US7499226B2/embodiment-3
- source: US7499226B2
- example: Embodiment 3, in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 1.48 to 1.825
- f_number: 9.1 to 9.1
- half_field_deg: 60.7
- wavelength_um: 0.5876
- reading: AI

## Description

A magnifying endoscope objective by Olympus Medical Systems Corp. from the patent "Magnifying
optical system for endoscope". It has 7 elements with spherical surfaces only. The focal length is
1.48 to 1.825 mm at f/9.1 to 9.1, with a half field of 60.7 degrees. It changes from the usual view
to a magnified view of a near object by moving one lens group. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | d6 | d8 |
|---|---|---|---|---|---|---|
| 1 | 1.48 | 9.1 | 60.7 | 23.5 | 3.26 | 0.39 |
| 2 | 1.537 | 9.1 | not given | 10.5 | 2.92 | 0.72 |
| 3 | 1.825 | 9.1 | not given | 3 | 1.53 | 2.12 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.45 | 1.883 / 40.78 | element 1 |
| 2 | 1.886 | 1 | air |  |
| 3 | infinity | 0.57 | 1.52287 / 59.89 | plane plate |
| 4 | infinity | 0.47 | air |  |
| 5 | -6.999 | 2.75 | 1.69895 / 30.13 | element 2 |
| 6 | -3.383 | d6 | air |  |
| 7 | 3.92 | 0.61 | 1.883 / 40.76 | element 3 |
| 8 | 9.496 | d8 | air |  |
| 9 | infinity | 0.09 | air | stop |
| 10 | 33.957 | 0.27 | 1.84666 / 23.78 | element 4 |
| 11 | 1.805 | 2.03 | 1.51633 / 64.14 | element 5 |
| 12 | -6.057 | 0.08 | air |  |
| 13 | 5.501 | 1.09 | 1.883 / 40.76 | element 6 |
| 14 | 3.662 | 0.77 | 1.801 / 34.97 | element 7 |
| 15 | -15.338 | 1.82 | air |  |
| 16 | infinity | 2 | 1.514 / 75 | plane plate |
| 17 | infinity | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.48 | mm | 0.00592 | printed | data of embodiment 3 in text.md |
| f_2 | focal length | position 2 | 1.537 | mm | 0.00615 | printed | data of embodiment 3 in text.md |
| f_3 | focal length | position 3 | 1.825 | mm | 0.0073 | printed | data of embodiment 3 in text.md |
| magnification_3 | lateral magnification | position 3 | -0.4 |  | 0.012 | printed | data of embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent says that the indices are for the e line, but they are the catalogue values of the
  glasses at the d line (1.51633 / 64.14, 1.883 / 40.78). So the lens is entered at the d line.
- The image lies on the back of the last glass plate.
- The table was read by an AI from the text of the patent and traced before it was taken.
