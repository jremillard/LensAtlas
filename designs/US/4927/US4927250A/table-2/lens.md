# Stabilised video zoom lens at its wide angle end, 8.799 mm, f/1.4

- lens: US4927250A/table-2
- source: US4927250A
- example: Table 2 in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.7993
- f_number: 1.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Optical system for compensating chromatic
abherration of image". It has 21 elements with spherical surfaces only. The focal length is 8.7993
mm at f/1.4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not marked. Surface 21 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1 | 1.51633 / 64.1 | element 1 |
| 2 | infinity | 3.5 | 1.4059 | element 2 |
| 3 | infinity | 1 | 1.51633 / 64.1 | element 3 |
| 4 | infinity | 2.3 | air |  |
| 5 | 131.05 | 2 | 1.80518 / 25.4 | element 4 |
| 6 | 41.287 | 8.1 | 1.60311 / 60.7 | element 5 |
| 7 | -102.213 | 0.15 | air |  |
| 8 | 32.037 | 4.5 | 1.6968 / 55.5 | element 6 |
| 9 | 96.6 | 1.597 | air |  |
| 10 | 90.607 | 1 | 1.7725 / 49.6 | element 7 |
| 11 | 14.094 | 3.86 | air |  |
| 12 | -17.7 | 1 | 1.735 / 49.8 | element 8 |
| 13 | 17.707 | 3.2 | 1.84666 / 23.9 | element 9 |
| 14 | -320.118 | 22.796 | air |  |
| 15 | -22.01 | 1 | 1.6968 / 55.5 | element 10 |
| 16 | -280.077 | 3.16 | air |  |
| 17 | 63.7 | 4.2 | 1.713 / 53.8 | element 11 |
| 18 | -25.615 | 0.2 | air |  |
| 19 | infinity | 6 | 1.51633 / 64.1 | element 12 |
| 20 | infinity | 4.8 | air |  |
| 21 | infinity | 2.05 | air |  |
| 22 | 39.812 | 3 | 1.713 / 53.8 | element 13 |
| 23 | -222.982 | 2.86 | air |  |
| 24 | -18.753 | 1 | 1.84666 / 23.9 | element 14 |
| 25 | -43.535 | 0.15 | air |  |
| 26 | 19.556 | 3.9 | 1.6968 / 55.5 | element 15 |
| 27 | 132.076 | 8.63 | air |  |
| 28 | 31.909 | 1.1 | 1.8061 / 40.9 | element 16 |
| 29 | 11.944 | 2.7 | air |  |
| 30 | -38.121 | 2.5 | 1.53172 / 48.9 | element 17 |
| 31 | -19.29 | 0.15 | air |  |
| 32 | 15.972 | 4.2 | 1.84666 / 23.9 | element 18 |
| 33 | 1335.197 | 0.5 | air |  |
| 34 | infinity | 0.75 | 1.92286 / 20.9 | element 19 |
| 35 | 9.998 | 8.25 | 1.883 / 40.8 | element 20 |
| 36 | -225.55 | 3 | air |  |
| 37 | infinity | 5.5 | 1.51633 / 64.1 | element 21 |
| 38 | infinity | 1.623609 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 50.16 | mm | 0.201 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 8.7993). The text
  prints F = 50.16 and 2W = 9.1 degrees and says that the lens is shown at the telephoto end. The
  printed spaces give 8.799 mm in both tables, with a sharp image: they are the spaces of the wide
  angle end of this video zoom lens. With spaces 9 and 14 for the telephoto end (about 23.4 and 2.7)
  the lens reaches 50 mm. The lens is filed as the table prints it.
- Surfaces 1 to 4 are a prism of variable angle: a liquid between two glass plates, here with
  parallel faces. No Abbe number is printed for the liquid. The unit with surfaces 22 to 25 moves
  sideways to correct the colours.
- The table was read by an AI from the text of the patent and traced before it was taken.
