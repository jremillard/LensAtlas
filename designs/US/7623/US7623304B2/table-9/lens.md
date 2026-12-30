# Projection lens, 13 elements, 15.93 mm, f/2.29

- lens: US7623304B2/table-9
- source: US7623304B2
- example: Table 9 in text.md
- type: projection lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 15.93
- f_number: 2.29
- half_field_deg: 33.01
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Casio for a projector with a micromirror display (DMD). The rows run from the
screen side to the display. It has 13 elements with spherical surfaces only. The focal length is
15.93 mm at f/2.29. The last two surfaces are the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 1700 from surface 1.
- Stop: not given in the text. Use surface 15. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.01 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.98 | 1.2 | 1.834 / 37.35 | element 1 |
| 2 | 13.482 | 6.38 | air |  |
| 3 | -130.826 | 3.18 | 1.834 / 37.35 | element 2 |
| 4 | -36.605 | 0.2 | air |  |
| 5 | -196.491 | 1.2 | 1.8042 / 46.49 | element 3 |
| 6 | 21.131 | 2.28 | air |  |
| 7 | 236.371 | 2.78 | 1.84666 / 23.78 | element 4 |
| 8 | 31.509 | 6.41 | air |  |
| 9 | 1282.571 | 3.97 | 1.713 / 53.93 | element 5 |
| 10 | -33.675 | 2.91 | air |  |
| 11 | -18.143 | 3.98 | 1.48749 / 70.45 | element 6 |
| 12 | -15.82 | 0.2 | air |  |
| 13 | 54.974 | 4 | 1.84666 / 23.78 | element 7 |
| 14 | 1357.46 | 26.83 | air |  |
| 15 | -37.349 | 1.2 | 1.8042 / 46.49 | element 8 |
| 16 | 21.968 | 5.12 | 1.48749 / 70.45 | element 9 |
| 17 | -29.35 | 6.64 | air |  |
| 18 | 41.567 | 5.83 | 1.48749 / 70.45 | element 10 |
| 19 | -29.086 | 0.2 | air |  |
| 20 | 39.912 | 1.2 | 1.8061 / 33.27 | element 11 |
| 21 | 16.339 | 6.93 | 1.48749 / 70.45 | element 12 |
| 22 | -157.065 | 34 | air |  |
| 23 | -100 | 3 | 1.7725 / 49.65 | element 13 |
| 24 | -44 | 0.63 | air |  |
| 25 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 26 | infinity | 0.638727 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.93 | mm | 0.0637 | printed | Table 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 15 is where the chief rays cross the axis at the when the light falls on the display as
  the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 111.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
