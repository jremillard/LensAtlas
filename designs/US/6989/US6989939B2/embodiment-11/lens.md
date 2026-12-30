# Zoom projector lens 15.1 to 17.97 mm F/1.94, embodiment 11

- lens: US6989939B2/embodiment-11
- source: US6989939B2
- example: Numerical embodiment 11, in text.md
- type: zoom projection lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.1 to 17.97
- f_number: 1.94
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

| position | d6 | d12 | d21 | d24 | focal length | F-number | half field (deg) |
|---|---|---|---|---|---|---|---|
| 1 | 20.24 | 2.8 | 1.84 | 0.5 | 15.1 | 1.94 | 29.1 |
| 2 | 14.03 | 4.19 | 2.47 | 4.68 | 16.29 | not given | not given |
| 3 | 7.83 | 7 | 1.69 | 8.86 | 17.97 | 2 | 25.05 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 132.386 | 4 | 1.81185/25.4 |  |
| 2 | 518.208 | 0.1 | air |  |
| 3 | 65.996 | 2.5 | 1.48898/70.2 |  |
| 4 | 29.289 | 8.11 | air |  |
| 5 | 146.039 | 2.5 | 1.48898/70.2 |  |
| 6 | 34.481 | d6 | air |  |
| 7 | 64.915 | 2 | 1.77582/49.6 |  |
| 8 | 41.536 | 33.85 | air |  |
| 9 | 429.6 | 2 | 1.81028/40.9 |  |
| 10 | 2111.95 | 2.27 | air |  |
| 11 | 41.435 | 2.5 | 1.70384/30.1 |  |
| 12 | -426.038 | d12 | air |  |
| 13 | 85.899 | 1.5 | 1.78968/44.2 |  |
| 14 | 16.13 | 4.28 | air |  |
| 15 | 69.615 | 2.5 | 1.81028/40.9 | stop at this surface |
| 16 | -826.347 | 18.68 | air |  |
| 17 | -145.035 | 4.59 | 1.78968/44.2 |  |
| 18 | -25.005 | 0.15 | air |  |
| 19 | -69.546 | 4.5 | 1.72305/50.2 |  |
| 20 | -21.058 | 1.5 | 1.81028/40.9 |  |
| 21 | 142.425 | d21 | air |  |
| 22 | 272.798 | 1.4 | 1.70384/30.1 |  |
| 23 | 34.236 | 6.5 | 1.48898/70.2 |  |
| 24 | -40.394 | d24 | air |  |
| 25 | 54.596 | 4 | 1.69948/55.5 |  |
| 26 | -195.203 | 2 | air |  |
| 27 | infinity | 40 | 1.74753/44.8 | prism block |
| 28 | infinity | 25 | 1.74753/44.8 | prism block |
| 29 | infinity | 6.981926 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.1 | mm | 0.0604 | printed | zoom table |
| f_2 | focal length | position 2 | 16.29 | mm | 0.0652 | printed | zoom table |
| f_3 | focal length | position 3 | 17.97 | mm | 0.0719 | printed | zoom table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent calls the last zoom distance d26; it is d24, the only variable one left.
- The F-number is printed only for the two ends of the zoom range.
- The aberration plots are for a screen 2.1 m in front of the lens; the table holds the spacings for
  a far screen, for which the image stays at one place over the zoom range.
- The last thickness, from the prism block to the display, is not printed; it is calculated for a
  far screen.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Wavelength: the text gives the d line only for embodiments 1 to 3. In this table every index is
  that of a known glass at 550 nm, for example 1.51805 for the glass with 1.51633 at the d line. The
  plots of this embodiment take 550 nm as their reference too.
