# Zoom projection lens, 70 to 120 mm F/3.4

- lens: US4824223A/claim-2
- source: US4824223A
- example: Table in claim 2, in text.md
- type: zoom projection lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- f_number: 3.4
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
| 1 | 70 | 51 | 0.7 | 57.8559 |
| 2 | 120 | 2.139 | 49.561 | 54.1352 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -141.25 | 2 | 1.487 / 70.41 |  |
| 2 | 262.27 | d2 | air |  |
| 3 | 53.858 | 3.5 | 1.713 / 53.83 |  |
| 4 | 205.35 | 7 | air |  |
| 5 | 57.876 | 9.6 | 1.805 / 25.43 |  |
| 6 | 32.313 | 1.105 | air |  |
| 7 | 45.643 | 3.2 | 1.713 / 53.83 |  |
| 8 | 117.15 | d8 | air |  |
| 9 | 22.582 | 7.6 | 1.744 / 54.77 |  |
| 10 | 34.227 | 1.837 | air |  |
| 11 | -658.79 | 1.2 | 1.773 / 32.21 |  |
| 12 | 26.799 | 6.4 | air |  |
| 13 | 81.752 | 3.5 | 1.744 / 54.77 |  |
| 14 | -81.752 | d14 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 70 | mm | 2.8 | printed | claim |
| f_2 | focal length | position 2 | 120 | mm | 3.6 | printed | claim |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: the claim prints 24.582 for r9. With it the light does not come together, and the focal
  lengths are 91 and 146 mm. With 22.582 the path difference on the axis falls from many waves to
  below one, and the focal lengths differ from the printed range by the same 4 and 2 percent as in
  the lens of claim 3.
- The focal lengths of the table are 72.6 and 117.7 mm. The patent names the range 70 to 120 mm, so
  its numbers are probably rounded or for other positions. The overall length agrees with the text
  to the last digit, and the light on the axis comes together within about a wavelength, so the
  table is right.
- The lens is not parfocal in the table: the picture moves with the focal length, so it has to be
  focused again.
- The table was read by an AI from the text of the patent and traced before it was taken.
