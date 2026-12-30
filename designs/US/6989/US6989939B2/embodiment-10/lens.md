# Zoom projector lens 15.09 to 17.97 mm F/1.97, embodiment 10

- lens: US6989939B2/embodiment-10
- source: US6989939B2
- example: Numerical embodiment 10, in text.md
- type: zoom projection lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.09 to 17.97
- f_number: 1.97
- half_field_deg: 29.1
- wavelength_um: 0.55
- reading: AI

## Description

A zoom lens for a projector with liquid crystal displays, by Canon. The first group is negative and
stays in place, so there is much room behind the lens for the prisms that join the three colors.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 550 nm (green), see the notes. The Abbe number is that of the d line.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | d6 | d12 | d21 | d26 | focal length | F-number | half field (deg) |
|---|---|---|---|---|---|---|---|
| 1 | 19.23 | 2.79 | 1.93 | 0.5 | 15.09 | 1.97 | 29.1 |
| 2 | 12.44 | 4.6 | 3.06 | 4.35 | 16.32 | not given | not given |
| 3 | 5.64 | 7.64 | 2.96 | 8.21 | 17.97 | 2 | 25.05 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 118.138 | 4 | 1.81185/25.4 |  |
| 2 | 379.689 | 0.1 | air |  |
| 3 | 63.562 | 2.5 | 1.48898/70.2 |  |
| 4 | 29.666 | 7.82 | air |  |
| 5 | 120.033 | 2.5 | 1.48898/70.2 |  |
| 6 | 34.869 | d6 | air |  |
| 7 | 89.046 | 2 | 1.77582/49.6 |  |
| 8 | 43.255 | 32.17 | air |  |
| 9 | 559.238 | 1.5 | 1.81028/40.9 |  |
| 10 | 1216.286 | 3.23 | air |  |
| 11 | 41.462 | 2.5 | 1.70384/30.1 |  |
| 12 | -271.281 | d12 | air |  |
| 13 | 173.792 | 1.5 | 1.78968/44.2 |  |
| 14 | 17.073 | 4.28 | air |  |
| 15 | 58.915 | 2.5 | 1.81028/40.9 | stop at this surface |
| 16 | -423.087 | 18.58 | air |  |
| 17 | -126.426 | 4.47 | 1.78968/44.2 |  |
| 18 | -25.063 | 0.15 | air |  |
| 19 | -67.485 | 4.5 | 1.72305/50.2 |  |
| 20 | -20.662 | 1.5 | 1.81028/40.9 |  |
| 21 | 179.796 | d21 | air |  |
| 22 | -1206.535 | 1.4 | 1.70384/30.1 |  |
| 23 | 35.493 | 6.5 | 1.48898/70.2 |  |
| 24 | -47.582 | 0.15 | air |  |
| 25 | 1122.511 | 2.5 | 1.72305/50.2 |  |
| 26 | -270.824 | d26 | air |  |
| 27 | 60.033 | 4 | 1.69948/55.5 |  |
| 28 | -124.095 | 2 | air |  |
| 29 | infinity | 40 | 1.74753/44.8 | prism block |
| 30 | infinity | 25 | 1.74753/44.8 | prism block |
| 31 | infinity | 6.984374 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.09 | mm | 0.0604 | printed | zoom table |
| f_2 | focal length | position 2 | 16.32 | mm | 0.0653 | printed | zoom table |
| f_3 | focal length | position 3 | 17.97 | mm | 0.0719 | printed | zoom table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The F-number is printed only for the two ends of the zoom range.
- The aberration plots are for a screen 2.1 m in front of the lens; the table holds the spacings for
  a far screen, for which the image stays at one place over the zoom range.
- The last thickness, from the prism block to the display, is not printed; it is calculated for a
  far screen.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Wavelength: the text gives the d line only for embodiments 1 to 3. In this table every index is
  that of a known glass at 550 nm, for example 1.51805 for the glass with 1.51633 at the d line. The
  plots of this embodiment take 550 nm as their reference too.
