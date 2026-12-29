# Zoom projector lens 15.3 to 18.3 mm F/2, embodiment 2

- lens: US6989939B2/embodiment-2
- source: US6989939B2
- example: Numerical embodiment 2, in text.md
- type: zoom projection lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.3 to 18.3
- f_number: 2.0
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a projector with liquid crystal displays, by Canon. The first group is negative and
stays in place, so there is much room behind the lens for the prisms that join the three colors.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | d10 | d19 | d22 | d26 | d30 | focal length | F-number |
|---|---|---|---|---|---|---|---|
| 1 | 11.9 | 1.47 | 1 | 3 | 4.4 | 15.3 | 2 |
| 2 | 7.75 | 1.96 | 5.53 | 2.33 | 4.21 | 16.3 | not given |
| 3 | 0.48 | 3.28 | 13.88 | 0.15 | 3.99 | 18.3 | 2.3 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 123.812 | 3.811 | 1.51633/64.1 |  |
| 2 | -311.006 | 0.15 | air |  |
| 3 | 52.482 | 1.7 | 1.69680/55.5 |  |
| 4 | 24.197 | 4.815 | air |  |
| 5 | 116.908 | 1.7 | 1.69680/55.5 |  |
| 6 | 32.549 | 7.522 | air |  |
| 7 | -29.619 | 1.7 | 1.69680/55.5 |  |
| 8 | 117.55 | 6.366 | air |  |
| 9 | -123.304 | 4.773 | 1.83400/37.2 |  |
| 10 | -35.252 | d10 | air |  |
| 11 | 80.895 | 4.891 | 1.63980/34.5 |  |
| 12 | -90.556 | 26.694 | air |  |
| 13 | 374.281 | 1.7 | 1.72000/50.2 |  |
| 14 | 19.853 | 1.14497 | air |  |
| 15 | 28.366 | 2.91551 | 1.61293/37.0 |  |
| 16 | 96.68 | 11.971 | air |  |
| 17 | infinity | 0.3 | air | stop stop |
| 18 | 50.441 | 4.457 | 1.65844/50.9 |  |
| 19 | -31.225 | d19 | air |  |
| 20 | -43.587 | 1.7 | 1.83400/37.2 |  |
| 21 | 31.14 | 4.955 | 1.51633/64.1 |  |
| 22 | -31.15 | d22 | air |  |
| 23 | -26.247 | 2.2 | 1.83400/37.2 |  |
| 24 | 58.237 | 0.15 | air |  |
| 25 | 49.007 | 5.542 | 1.80518/25.4 |  |
| 26 | -29.326 | d26 | air |  |
| 27 | -38.974 | 1.7 | 1.80518/25.4 |  |
| 28 | 26.858 | 11.775 | 1.60311/60.6 |  |
| 29 | -19.557 | 2.1 | 1.84666/23.8 |  |
| 30 | -30.998 | d30 | air |  |
| 31 | 72.772 | 5.087 | 1.84666/23.8 |  |
| 32 | -88.527 | 1 | air |  |
| 33 | infinity | 60 | 1.74400/44.8 | prism block |
| 34 | infinity | 6 | 1.51633/64.1 | prism block |
| 35 | infinity | 8.944265 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.3 | mm | 0.12 | printed | zoom table |
| f_2 | focal length | position 2 | 16.3 | mm | 0.12 | printed | zoom table |
| f_3 | focal length | position 3 | 18.3 | mm | 0.12 | printed | zoom table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The F-number is printed only for the two ends of the zoom range.
- The focal lengths are printed with one digit after the point; they agree within 0.7 %. The image
  stays at one place within 0.03 mm.
- The last thickness, from the prism block to the display, is not printed; it is calculated for a
  far screen.
- Field: the text gives none for this example.
- The table was read by an AI from the text of the patent and traced before it was taken.
