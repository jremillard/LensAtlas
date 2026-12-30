# Zoom projector lens 15.33 to 18.18 mm F/2, embodiment 13

- lens: US6989939B2/embodiment-13
- source: US6989939B2
- example: Numerical embodiment 13, in text.md
- type: zoom projection lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.33 to 18.18
- f_number: 2.0
- half_field_deg: 29.0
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
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | d10 | d19 | d22 | d26 | d31 | focal length | F-number | half field (deg) |
|---|---|---|---|---|---|---|---|---|
| 1 | 15.68 | 1.96 | 1.59 | 4.39 | 1 | 15.33 | 2 | 29 |
| 2 | 9.77 | 2.4 | 6.58 | 4.66 | 1.2 | 16.67 | not given | not given |
| 3 | 3.86 | 3.17 | 11.25 | 4.92 | 1.41 | 18.18 | 2.22 | 25.05 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 184.132 | 4 | 1.69948/55.5 |  |
| 2 | -872.355 | 0.15 | air |  |
| 3 | 84.775 | 1.8 | 1.62528/58.2 |  |
| 4 | 23.975 | 7.17 | air |  |
| 5 | -211.644 | 1.6 | 1.62528/58.2 |  |
| 6 | 48.306 | 5.6 | air |  |
| 7 | -61.699 | 1.6 | 1.62528/58.2 |  |
| 8 | 101.726 | 3.2 | air |  |
| 9 | -385.395 | 6 | 1.83876/37.2 |  |
| 10 | -46.991 | d10 | air |  |
| 11 | 45.539 | 5 | 1.60678/38.0 |  |
| 12 | -127.159 | 14.89 | air |  |
| 13 | 33.093 | 1.4 | 1.69948/55.5 |  |
| 14 | 15.846 | 18.65 | air |  |
| 15 | -55.612 | 3 | 1.65174/33.8 |  |
| 16 | -37.978 | 3.6 | air |  |
| 17 | infinity | 0 | air | stop at this surface |
| 18 | 302.145 | 3.5 | 1.66120/50.9 |  |
| 19 | -27.672 | d19 | air |  |
| 20 | -25.714 | 0.85 | 1.83876/37.2 |  |
| 21 | 58.863 | 5.5 | 1.51805/64.1 |  |
| 22 | -20.616 | d22 | air |  |
| 23 | -27.086 | 1.4 | 1.83876/37.2 |  |
| 24 | 40.77 | 0.15 | air |  |
| 25 | 34.874 | 4 | 1.81185/25.4 |  |
| 26 | -63.73 | d26 | air |  |
| 27 | -592.565 | 2 | 1.81185/25.4 |  |
| 28 | 29.177 | 0.27 | air |  |
| 29 | 31.438 | 14.07 | 1.60524/60.6 |  |
| 30 | -18.442 | 1.4 | 1.81185/25.4 |  |
| 31 | -34.49 | d31 | air |  |
| 32 | 157.034 | 5.71 | 1.85415/23.8 |  |
| 33 | -57.974 | 1 | air |  |
| 34 | infinity | 60 | 1.74753/44.8 | prism block |
| 35 | infinity | 6 | 1.51805/64.1 | prism block |
| 36 | infinity | 9.991238 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.33 | mm | 0.0613 | printed | zoom table |
| f_2 | focal length | position 2 | 16.67 | mm | 0.0667 | printed | zoom table |
| f_3 | focal length | position 3 | 18.18 | mm | 0.0727 | printed | zoom table |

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
