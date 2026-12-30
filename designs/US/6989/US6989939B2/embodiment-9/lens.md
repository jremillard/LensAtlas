# Zoom projector lens 15.11 to 17.98 mm F/1.98, embodiment 9

- lens: US6989939B2/embodiment-9
- source: US6989939B2
- example: Numerical embodiment 9, in text.md
- type: zoom projection lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.11 to 17.98
- f_number: 1.98
- half_field_deg: 29.05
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
- Half field: 29.05 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | d6 | d12 | d14 | d21 | d26 | focal length | F-number | half field (deg) |
|---|---|---|---|---|---|---|---|---|
| 1 | 19.7 | 2.79 | 4.28 | 2.1 | 0.5 | 15.11 | 1.98 | 29.05 |
| 2 | 12.3 | 5.11 | 4.28 | 2.96 | 4.72 | 16.48 | not given | not given |
| 3 | 4.89 | 7.38 | 4.33 | 3.83 | 8.93 | 17.98 | 2 | 25.05 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 116.411 | 4 | 1.81185/25.4 |  |
| 2 | 366.288 | 0.1 | air |  |
| 3 | 64.428 | 2.5 | 1.48898/70.2 |  |
| 4 | 29.571 | 8.43 | air |  |
| 5 | 130.438 | 2.5 | 1.48898/70.2 |  |
| 6 | 36.973 | d6 | air |  |
| 7 | 76.885 | 2 | 1.77582/49.6 |  |
| 8 | 36.028 | 31.21 | air |  |
| 9 | 344.55 | 1.5 | 1.81028/40.9 |  |
| 10 | 177.414 | 2.45 | air |  |
| 11 | 46.425 | 2.5 | 1.70384/30.1 |  |
| 12 | -119.52 | d12 | air |  |
| 13 | 260.329 | 1.5 | 1.78968/44.2 |  |
| 14 | 18.197 | d14 | air |  |
| 15 | 48.254 | 2.5 | 1.81028/40.9 | stop at this surface |
| 16 | -362.887 | 17.68 | air |  |
| 17 | -217.908 | 5.27 | 1.78968/44.2 |  |
| 18 | -26.494 | 0.15 | air |  |
| 19 | -62.969 | 4.5 | 1.72305/50.2 |  |
| 20 | -20.305 | 1.5 | 1.81028/40.9 |  |
| 21 | 144.925 | d21 | air |  |
| 22 | -459.74 | 1.4 | 1.70384/30.1 |  |
| 23 | 35.027 | 7 | 1.48898/70.2 |  |
| 24 | -45.952 | 0.15 | air |  |
| 25 | 569.94 | 2.5 | 1.72305/50.2 |  |
| 26 | -253.241 | d26 | air |  |
| 27 | 69.101 | 4 | 1.69948/55.5 |  |
| 28 | -106.247 | 2 | air |  |
| 29 | infinity | 40 | 1.74753/44.8 | prism block |
| 30 | infinity | 25 | 1.74753/44.8 | prism block |
| 31 | infinity | 6.972168 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.11 | mm | 0.0604 | printed | zoom table |
| f_2 | focal length | position 2 | 16.48 | mm | 0.0659 | printed | zoom table |
| f_3 | focal length | position 3 | 17.98 | mm | 0.0719 | printed | zoom table |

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
