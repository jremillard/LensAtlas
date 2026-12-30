# Zoom projection lens, 85 to 145 mm F/4

- lens: US4824223A/claim-3
- source: US4824223A
- example: Table in claim 3, in text.md
- type: zoom projection lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- f_number: 4
- wavelength_um: 0.5876
- reading: AI

## Description

A short zoom lens for slide projectors, by Docter-Optic-Wetzlar. Seven single lenses without any
cemented surface. One negative lens stands in front, a group of three moves as one piece, and three
more lenses follow. From the patent "Projection objective with variable focal length". The light is
traced from the screen to the slide.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 9. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d2 | d8 | d14 |
|---|---|---|---|---|
| 1 | 85 | 51 | 0.7 | 72.0276 |
| 2 | 145 | 2.14 | 49.56 | 66.646 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -149.62 | 2 | 1.487 / 70.41 |  |
| 2 | 237.14 | d2 | air |  |
| 3 | 53.858 | 3.5 | 1.713 / 53.83 |  |
| 4 | 205.35 | 7 | air |  |
| 5 | 57.876 | 9.6 | 1.805 / 25.43 |  |
| 6 | 32.313 | 1.105 | air |  |
| 7 | 45.643 | 3.2 | 1.713 / 53.83 |  |
| 8 | 117.15 | d8 | air |  |
| 9 | 22.876 | 6 | 1.744 / 54.77 |  |
| 10 | 33.256 | 1.289 | air |  |
| 11 | 113.83 | 1.2 | 1.648 / 33.05 |  |
| 12 | 22.549 | 12.4 | air |  |
| 13 | 73.388 | 3 | 1.744 / 54.77 |  |
| 14 | -570.49 | d14 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 85 | mm | 3.4 | printed | claim |
| f_2 | focal length | position 2 | 145 | mm | 4.35 | printed | claim |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal lengths of the table are 88.3 and 141.9 mm. The patent names the range 85 to 145 mm, so
  its numbers are probably rounded or for other positions. The overall length agrees with the text
  to the last digit, and the light on the axis comes together within about a wavelength, so the
  table is right.
- The lens is not parfocal in the table: the picture moves with the focal length, so it has to be
  focused again.
- The table was read by an AI from the text of the patent and traced before it was taken.
