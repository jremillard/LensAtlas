# Zoom projector lens 15.21 to 18 mm F/2, embodiment 8

- lens: US6989939B2/embodiment-8
- source: US6989939B2
- example: Numerical embodiment 8, in text.md
- type: zoom projection lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.21 to 18
- f_number: 2.0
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
- Field: image heights up to 8.4.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | d6 | d12 | d15 | focal length | F-number |
|---|---|---|---|---|---|
| 1 | 21.69 | 1.29 | 4.89 | 15.21 | 2 |
| 2 | 12.76 | 2.83 | 4.88 | 16.6 | 2 |
| 3 | 5.19 | 4.37 | 4.86 | 18 | 2 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 175.392 | 4 | 1.81185/25.4 |  |
| 2 | 1216.091 | 0.1 | air |  |
| 3 | 103.026 | 3 | 1.48898/70.2 |  |
| 4 | 37.616 | 6.82 | air |  |
| 5 | 149.173 | 3 | 1.48898/70.2 |  |
| 6 | 44.139 | d6 | air |  |
| 7 | 97.03 | 2 | 1.78968/44.2 |  |
| 8 | 46.636 | 41.36 | air |  |
| 9 | 182.431 | 2 | 1.81028/40.9 |  |
| 10 | -168.869 | 0.2 | air |  |
| 11 | 57.339 | 2.5 | 1.70384/30.1 |  |
| 12 | -271.234 | d12 | air |  |
| 13 | -315.053 | 2 | 1.70384/30.1 |  |
| 14 | -60.802 | 1.5 | 1.78968/44.2 |  |
| 15 | 17.288 | d15 | air |  |
| 16 | 51.211 | 2.5 | 1.81028/40.9 | stop at this surface |
| 17 | -518.42 | 17.98 | air |  |
| 18 | -198.766 | 4.37 | 1.78968/44.2 |  |
| 19 | -26.525 | 0.15 | air |  |
| 20 | -123.791 | 5 | 1.72305/50.2 |  |
| 21 | -21.176 | 2 | 1.81028/40.9 |  |
| 22 | 127.513 | 2.58 | air |  |
| 23 | -133.068 | 1.4 | 1.70384/30.1 |  |
| 24 | 33.241 | 8 | 1.48898/70.2 |  |
| 25 | -42.005 | 0.15 | air |  |
| 26 | 257.124 | 3 | 1.72305/50.2 |  |
| 27 | -6394.503 | 0.5 | air |  |
| 28 | 65.985 | 5 | 1.72305/50.2 |  |
| 29 | -118.482 | 2 | air |  |
| 30 | infinity | 40 | 1.74753/44.8 | prism block |
| 31 | infinity | 25 | 1.74753/44.8 | prism block |
| 32 | infinity | 6.974971 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.21 | mm | 0.06 | printed | zoom table |
| f_2 | focal length | position 2 | 16.6 | mm | 0.06 | printed | zoom table |
| f_3 | focal length | position 3 | 18 | mm | 0.06 | printed | zoom table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: the patent prints ".234" for the radius of surface 12; the digits before the point are
  lost. -271.234 is a guess with good support: only a value between about -260 and -280 keeps the
  image at one place over the zoom range, and example 10 of the same patent has -271.281 there. With
  it the focal lengths are 0.34 % shorter than printed, so a second small misprint is possible.
- The headline of the table (f = 28.78 to 34.48, angle of view 34.8 to 29.3 degrees) is copied from
  another example. The focal lengths printed over the zoom distances (15.21 to 18.00) are right;
  Table 2 gives an image circle of 16.8 mm.
- The aberration plots are for a screen 2.1 m in front of the lens; the table holds the spacings for
  a far screen, for which the image stays at one place over the zoom range.
- The last thickness, from the prism block to the display, is not printed; it is calculated for a
  far screen.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Wavelength: the text gives the d line only for embodiments 1 to 3. In this table every index is
  that of a known glass at 550 nm, for example 1.51805 for the glass with 1.51633 at the d line. The
  plots of this embodiment take 550 nm as their reference too.
