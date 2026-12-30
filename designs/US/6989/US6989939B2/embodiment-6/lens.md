# Zoom projector lens 28.78 to 34.42 mm F/1.6, embodiment 6

- lens: US6989939B2/embodiment-6
- source: US6989939B2
- example: Numerical embodiment 6, in text.md
- type: zoom projection lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.78 to 34.42
- f_number: 1.6
- half_field_deg: 17.35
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
- Half field: 17.35 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | d6 | d12 | d15 | focal length | F-number | half field (deg) |
|---|---|---|---|---|---|---|
| 1 | 23.58 | 3 | 3.15 | 28.78 | 1.6 | 17.35 |
| 2 | 15.45 | 6.98 | 2.24 | 31.54 | 1.6 | not given |
| 3 | 8.07 | 10.9 | 1.38 | 34.42 | 1.6 | 14.65 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 83.188 | 4 | 1.81028/40.9 |  |
| 2 | 549.175 | 0.1 | air |  |
| 3 | 51.85 | 2.3 | 1.51805/64.1 |  |
| 4 | 31.423 | 5.1 | air |  |
| 5 | 138.983 | 2 | 1.51805/64.1 |  |
| 6 | 41.999 | d6 | air |  |
| 7 | -60.445 | 1.3 | 1.70384/30.1 |  |
| 8 | 119.783 | 0.03 | air |  |
| 9 | 116.599 | 2.5 | 1.83897/42.7 |  |
| 10 | -86.363 | 0.2 | air |  |
| 11 | 60.063 | 2.5 | 1.78968/44.2 |  |
| 12 | -537.895 | d12 | air |  |
| 13 | -35.458 | 1.3 | 1.60524/60.6 |  |
| 14 | 18.555 | 4 | 1.81185/25.4 |  |
| 15 | 51.158 | d15 | air |  |
| 16 | 62.466 | 1.5 | 1.70384/30.1 | stop at this surface |
| 17 | 42.227 | 1.49 | air |  |
| 18 | -2271.505 | 3 | 1.69948/55.5 |  |
| 19 | -33.642 | 0.2 | air |  |
| 20 | 318.427 | 1.2 | 1.65174/33.8 |  |
| 21 | 29.536 | 3 | 1.80768/46.6 |  |
| 22 | 71.19 | 6.97 | air |  |
| 23 | -17.657 | 1.4 | 1.70384/30.1 |  |
| 24 | 65.392 | 8 | 1.48898/70.2 |  |
| 25 | -22.885 | 0.15 | air |  |
| 26 | 173.462 | 6 | 1.72305/50.2 |  |
| 27 | -38.778 | 0.5 | air |  |
| 28 | 45.697 | 4.5 | 1.60524/60.6 |  |
| 29 | infinity | 2 | air |  |
| 30 | infinity | 26 | 1.51805/64.1 | prism block |
| 31 | infinity | 23.3 | 1.81185/25.4 | prism block |
| 32 | infinity | 6.992011 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.78 | mm | 0.115 | printed | zoom table |
| f_2 | focal length | position 2 | 31.54 | mm | 0.126 | printed | zoom table |
| f_3 | focal length | position 3 | 34.42 | mm | 0.138 | printed | zoom table |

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
