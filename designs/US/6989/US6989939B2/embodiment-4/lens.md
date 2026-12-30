# Zoom projector lens 28.7 to 34.48 mm F/2, embodiment 4

- lens: US6989939B2/embodiment-4
- source: US6989939B2
- example: Numerical embodiment 4, in text.md
- type: zoom projection lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.7 to 34.48
- f_number: 2.0
- half_field_deg: 17.4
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
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | d6 | d12 | d15 | focal length | F-number | half field (deg) |
|---|---|---|---|---|---|---|
| 1 | 23.26 | 2.86 | 3.48 | 28.7 | 2 | 17.4 |
| 2 | 15.72 | 5.02 | 2.55 | 31.31 | 2 | not given |
| 3 | 8.14 | 7.63 | 1.19 | 34.48 | 2 | 14.65 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 79.288 | 3.5 | 1.83876/37.2 |  |
| 2 | 505.657 | 0.1 | air |  |
| 3 | 54.897 | 2.3 | 1.60678/38.0 |  |
| 4 | 34.189 | 5.72 | air |  |
| 5 | 270.019 | 2 | 1.60678/38.0 |  |
| 6 | 43.527 | d6 | air |  |
| 7 | 55.486 | 1.3 | 1.76787/26.5 |  |
| 8 | 41.852 | 0.95 | air |  |
| 9 | 200.344 | 2 | 1.81028/40.9 |  |
| 10 | 143904.297 | 0.2 | air |  |
| 11 | 35.985 | 2.5 | 1.83876/37.2 |  |
| 12 | 383.298 | d12 | air |  |
| 13 | -50.317 | 1.3 | 1.60524/60.6 |  |
| 14 | 15.728 | 2.5 | 1.81185/25.4 |  |
| 15 | 41.567 | d15 | air |  |
| 16 | 35.322 | 1 | 1.70384/30.1 | stop at this surface |
| 17 | 23.548 | 2.13 | air |  |
| 18 | -43.974 | 2.3 | 1.69948/55.5 |  |
| 19 | -26.547 | 0.2 | air |  |
| 20 | 50.585 | 2 | 1.66120/50.9 |  |
| 21 | -213.646 | 1 | 1.85410/23.9 |  |
| 22 | 74.781 | 5.48 | air |  |
| 23 | -14.562 | 1.4 | 1.70384/30.1 |  |
| 24 | 106.916 | 7 | 1.48898/70.2 |  |
| 25 | -19.132 | 0.15 | air |  |
| 26 | 374.447 | 6 | 1.69948/55.5 |  |
| 27 | -30.622 | 0.5 | air |  |
| 28 | 46.892 | 4 | 1.60524/60.6 |  |
| 29 | infinity | 2 | air |  |
| 30 | infinity | 26 | 1.51805/64.1 | prism block |
| 31 | infinity | 23.3 | 1.81185/25.4 | prism block |
| 32 | infinity | 6.996335 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.7 | mm | 0.115 | printed | zoom table |
| f_2 | focal length | position 2 | 31.31 | mm | 0.125 | printed | zoom table |
| f_3 | focal length | position 3 | 34.48 | mm | 0.138 | printed | zoom table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aberration plots are for a screen 2.85 m in front of the lens; the table holds the spacings
  for a far screen, for which the image stays at one place over the zoom range.
- The last thickness, from the prism block to the display, is not printed; it is calculated for a
  far screen.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Wavelength: the text gives the d line only for embodiments 1 to 3. In this table every index is
  that of a known glass at 550 nm, for example 1.51805 for the glass with 1.51633 at the d line. The
  plots of this embodiment take 550 nm as their reference too.
