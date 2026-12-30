# Zoom projector lens 28.77 to 34.39 mm F/1.6, embodiment 5

- lens: US6989939B2/embodiment-5
- source: US6989939B2
- example: Numerical embodiment 5, in text.md
- type: zoom projection lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.77 to 34.39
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
| 1 | 24.72 | 3.59 | 2.62 | 28.77 | 1.6 | 17.35 |
| 2 | 15.62 | 7.85 | 2.06 | 31.54 | 1.6 | not given |
| 3 | 7.48 | 12.03 | 1.58 | 34.39 | 1.6 | 14.65 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 84.827 | 3.5 | 1.81028/40.9 |  |
| 2 | 535.92 | 0.1 | air |  |
| 3 | 56.281 | 2.3 | 1.51805/64.1 |  |
| 4 | 33.298 | 4.74 | air |  |
| 5 | 189.847 | 2 | 1.51805/64.1 |  |
| 6 | 46.931 | d6 | air |  |
| 7 | -59.236 | 1.3 | 1.70384/30.1 |  |
| 8 | 306.917 | 0.12 | air |  |
| 9 | 436.589 | 2.5 | 1.83897/42.7 |  |
| 10 | -77.033 | 0.2 | air |  |
| 11 | 70.197 | 2.5 | 1.78968/44.2 |  |
| 12 | -233.799 | d12 | air |  |
| 13 | -32.828 | 1.3 | 1.60524/60.6 |  |
| 14 | 17.707 | 4 | 1.81185/25.4 |  |
| 15 | 52.714 | d15 | air |  |
| 16 | 84.92 | 1.5 | 1.70384/30.1 | stop at this surface |
| 17 | 48.989 | 1.37 | air |  |
| 18 | -650.383 | 3 | 1.69948/55.5 |  |
| 19 | -30.728 | 0.2 | air |  |
| 20 | -131.797 | 1.2 | 1.65174/33.8 |  |
| 21 | 36.173 | 3 | 1.80768/46.6 |  |
| 22 | 1491.47 | 5.39 | air |  |
| 23 | -17.595 | 1.4 | 1.70384/30.1 |  |
| 24 | 65.52 | 8 | 1.48898/70.2 |  |
| 25 | -22.298 | 0.15 | air |  |
| 26 | 136.588 | 6 | 1.72305/50.2 |  |
| 27 | -41.622 | 0.5 | air |  |
| 28 | 53.522 | 4.5 | 1.60524/60.6 |  |
| 29 | infinity | 2 | air |  |
| 30 | infinity | 26 | 1.51805/64.1 | prism block |
| 31 | infinity | 23.3 | 1.81185/25.4 | prism block |
| 32 | infinity | 7.313021 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.77 | mm | 0.115 | printed | zoom table |
| f_2 | focal length | position 2 | 31.54 | mm | 0.126 | printed | zoom table |
| f_3 | focal length | position 3 | 34.39 | mm | 0.138 | printed | zoom table |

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
