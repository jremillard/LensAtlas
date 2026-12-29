# Zoom projector lens 15.3 to 18.2 mm F/2, embodiment 1

- lens: US6989939B2/embodiment-1
- source: US6989939B2
- example: Numerical embodiment 1, in text.md
- type: zoom projection lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.3 to 18.2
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
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | d10 | d17 | d20 | d24 | d28 | focal length | F-number |
|---|---|---|---|---|---|---|---|
| 1 | 12.29 | 1 | 1 | 2.15 | 2.13 | 15.3 | 2 |
| 2 | 4.55 | 3.01 | 7.55 | 1.86 | 1.6 | 17.1 | not given |
| 3 | 0.97 | 4.08 | 11.22 | 1.21 | 1.09 | 18.2 | 2.3 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 113.9 | 3.811 | 1.72000/50.2 |  |
| 2 | -2324.594 | 0.15 | air |  |
| 3 | 51.859 | 1.6 | 1.69680/55.5 |  |
| 4 | 23.124 | 6.166 | air |  |
| 5 | 2309.678 | 1.6 | 1.69680/55.5 |  |
| 6 | 35.836 | 6.493 | air |  |
| 7 | -36.287 | 1.6 | 1.69680/55.5 |  |
| 8 | 107.216 | 7.128 | air |  |
| 9 | -95.912 | 4.56 | 1.83400/37.2 |  |
| 10 | -34.286 | d10 | air |  |
| 11 | 43.509 | 5.088 | 1.63980/34.5 |  |
| 12 | -1026.44 | 22.982 | air |  |
| 13 | 24.184 | 1.7 | 1.65160/58.6 |  |
| 14 | 15.689 | 20.56824 | air |  |
| 15 | infinity | 4.33424 | air | stop stop |
| 16 | 75.917 | 4.468 | 1.51633/64.1 |  |
| 17 | -27.394 | d17 | air |  |
| 18 | -52.882 | 1.5 | 1.83400/37.2 |  |
| 19 | 29.124 | 5.708 | 1.51823/58.9 |  |
| 20 | -29.134 | d20 | air |  |
| 21 | -28.832 | 1.6 | 1.83400/37.2 |  |
| 22 | 53.636 | 0.15 | air |  |
| 23 | 43.349 | 5.158 | 1.80518/25.4 |  |
| 24 | -43.359 | d24 | air |  |
| 25 | -72.144 | 1.6 | 1.80518/25.4 |  |
| 26 | 24.55 | 11.452 | 1.60311/60.6 |  |
| 27 | -24.56 | 1.6 | 1.80518/25.4 |  |
| 28 | -41.022 | d28 | air |  |
| 29 | 73.69 | 5.234 | 1.84666/23.8 |  |
| 30 | -73.68 | 1 | air |  |
| 31 | infinity | 60 | 1.74400/44.8 | prism block |
| 32 | infinity | 6 | 1.51633/64.1 | prism block |
| 33 | infinity | 10.16851 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.3 | mm | 0.12 | printed | zoom table |
| f_2 | focal length | position 2 | 17.1 | mm | 0.12 | printed | zoom table |
| f_3 | focal length | position 3 | 18.2 | mm | 0.12 | printed | zoom table |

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
