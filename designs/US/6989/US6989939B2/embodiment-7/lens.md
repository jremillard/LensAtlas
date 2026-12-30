# Zoom projector lens 28.7 to 34.48 mm F/2, embodiment 7

- lens: US6989939B2/embodiment-7
- source: US6989939B2
- example: Numerical embodiment 7, in text.md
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
| 1 | 31.85 | 2.68 | 1.86 | 28.7 | 2 | 17.4 |
| 2 | 21.17 | 7.16 | 1.43 | 31.56 | 2 | not given |
| 3 | 12.03 | 11.64 | 0.99 | 34.48 | 2 | 14.65 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 109.403 | 4 | 1.81028/40.9 |  |
| 2 | 1957.567 | 0.1 | air |  |
| 3 | 66.686 | 2.3 | 1.51805/64.1 |  |
| 4 | 38.539 | 4.26 | air |  |
| 5 | 175.433 | 2 | 1.51805/64.1 |  |
| 6 | 48.864 | d6 | air |  |
| 7 | -60.467 | 1.3 | 1.70384/30.1 |  |
| 8 | 72.597 | 0.11 | air |  |
| 9 | 78.956 | 3 | 1.83897/42.7 |  |
| 10 | -70.463 | 0.2 | air |  |
| 11 | 76.348 | 2.5 | 1.78968/44.2 |  |
| 12 | -795.795 | d12 | air |  |
| 13 | -30.825 | 1.3 | 1.60524/60.6 |  |
| 14 | 17.965 | 3.5 | 1.81185/25.4 |  |
| 15 | 70.954 | d15 | air |  |
| 16 | 43.652 | 1.5 | 1.70384/30.1 | stop at this surface |
| 17 | 37.953 | 2.06 | air |  |
| 18 | 124.147 | 3 | 1.69948/55.5 |  |
| 19 | -37.166 | 0.2 | air |  |
| 20 | 378.251 | 1.2 | 1.65174/33.8 |  |
| 21 | 23.611 | 2.6 | 1.80768/46.6 |  |
| 22 | 42.828 | 6.22 | air |  |
| 23 | -16.031 | 1.4 | 1.70384/30.1 |  |
| 24 | 65.11 | 7 | 1.48898/70.2 |  |
| 25 | -20.625 | 0.15 | air |  |
| 26 | 269.055 | 4.5 | 1.72305/50.2 |  |
| 27 | -38.925 | 0.5 | air |  |
| 28 | 40.502 | 4.5 | 1.60524/60.6 |  |
| 29 | infinity | 2 | air |  |
| 30 | infinity | 26 | 1.51805/64.1 | prism block |
| 31 | infinity | 23.3 | 1.81185/25.4 | prism block |
| 32 | infinity | 6.99766 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.7 | mm | 0.115 | printed | zoom table |
| f_2 | focal length | position 2 | 31.56 | mm | 0.126 | printed | zoom table |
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
