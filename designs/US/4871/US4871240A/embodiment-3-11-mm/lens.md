# Zoom lens, 17 elements, 11.272 mm, f/1.45

- lens: US4871240A/embodiment-3-11-mm
- source: US4871240A
- example: Embodiment 3, zoom position 11.272 mm in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.272
- f_number: 1.45
- half_field_deg: 26
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system having a lens unit with a
variable refractive power". It has 17 elements with spherical surfaces only. The focal length is
11.272 mm at f/1.45, with a half field of 26 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 26 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 109.993 | 2.66 | 1.80518 / 25.4 | element 1 |
| 2 | 47.886 | 9.95 | 1.51633 / 64.1 | element 2 |
| 3 | -154.805 | 0.15 | air |  |
| 4 | 44.56 | 6.66 | 1.60311 / 60.7 | element 3 |
| 5 | 279.089 | 1.05 | air |  |
| 6 | 375.28 | 1.23 | 1.7725 / 49.6 | element 4 |
| 7 | 19.204 | 5.06 | air |  |
| 8 | -25.1 | 1.1 | 1.6968 / 55.5 | element 5 |
| 9 | 20.443 | 3.25 | 1.84666 / 23.9 | element 6 |
| 10 | 607.24 | 33.85 | air |  |
| 11 | -187.744 | 1.68 | 1.4059 / 52.5 | element 7 |
| 12 | infinity | 1.32 | 1.72 / 43.7 | element 8 |
| 13 | 88.691 | 1.85 | air |  |
| 14 | infinity | 1 | air | stop |
| 15 | 101.857 | 2.99 | 1.6968 / 55.5 | element 9 |
| 16 | -67.647 | 0.1 | air |  |
| 17 | 36.621 | 3.88 | 1.6968 / 55.5 | element 10 |
| 18 | -88.85 | 1.69 | air |  |
| 19 | -35.061 | 2.61 | 1.84666 / 23.9 | element 11 |
| 20 | -111.316 | 0.1 | air |  |
| 21 | 127.344 | 4.32 | 1.62299 / 58.2 | element 12 |
| 22 | -56.488 | 19.23 | air |  |
| 23 | 13.294 | 3.6 | 1.509 / 34.7 | element 13 |
| 24 | infinity | 2.49 | 1.84666 / 23.9 | element 14 |
| 25 | 10.82 | 2.37 | air |  |
| 26 | -4065.417 | 2.56 | 1.53172 / 48.9 | element 15 |
| 27 | -40.622 | 0.1 | air |  |
| 28 | 12.561 | 5.85 | 1.64328 / 47.9 | element 16 |
| 29 | -246.554 | 3.35 | air |  |
| 30 | infinity | 6 | 1.51633 / 64.1 | element 17 |
| 31 | infinity | -0.0005361474 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.272 | mm | 0.0451 | printed | Embodiment 3, zoom position 11.272 mm in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent has a lens of soft material whose surface is pressed into another curvature while
  zooming (surfaces 11 and 23), so each zoom position is a lens of its own here.
- A second set of radii for surface 11, for an object 1 m away, is in the text and is not used here:
  the lens focuses with that surface.
- The text prints R29 = 246.554. It is -246.554, as in the sister embodiment 4: with the minus sign
  all three focal lengths follow within 0.01 % and the image stays in place, as printed they are 4 %
  too long.
- The index of the block at the end is printed as 1.511633 in some tables; it is 1.51633 (ν 64.1).
- The table was read by an AI from the text of the patent and traced before it was taken.
