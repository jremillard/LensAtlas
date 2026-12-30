# Projection lens, 14 elements, 16.03 mm, f/2.29

- lens: US7619833B2/table-12
- source: US7619833B2
- example: Table 12 in text.md
- type: projection lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 16.03
- f_number: 2.29
- half_field_deg: 32.835
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Casio for a projector with a micromirror display (DMD). The rows run from the
screen side to the display. It has 14 elements with spherical surfaces only. The focal length is
16.03 mm at f/2.29. The last two surfaces are the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 1700 from surface 1.
- Stop: not given in the text. Use surface 15. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.835 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.992 | 2.88 | 1.744 / 44.9 | element 1 |
| 2 | 275.933 | 0.2 | air |  |
| 3 | 36.846 | 1.2 | 1.78472 / 25.72 | element 2 |
| 4 | 11.498 | 5.32 | air |  |
| 5 | -778.005 | 1.2 | 1.618 / 63.38 | element 3 |
| 6 | 21.369 | 8.99 | air |  |
| 7 | 180.552 | 1.61 | 1.8061 / 33.27 | element 4 |
| 8 | 32.914 | 2.21 | air |  |
| 9 | 150.71 | 4.5 | 1.80518 / 25.46 | element 5 |
| 10 | -28.576 | 0.29 | air |  |
| 11 | 359.364 | 3.48 | 1.8042 / 46.5 | element 6 |
| 12 | -493.444 | 4.76 | air |  |
| 13 | -22.617 | 3.71 | 1.5168 / 64.2 | element 7 |
| 14 | -17.193 | 19.86 | air |  |
| 15 | 246.813 | 3.91 | 1.5168 / 64.2 | element 8 |
| 16 | -20.415 | 1.1 | air |  |
| 17 | -18.337 | 1.23 | 1.757 / 47.71 | element 9 |
| 18 | 20.339 | 6.75 | 1.5168 / 64.2 | element 10 |
| 19 | -38.454 | 2.38 | air |  |
| 20 | 41.578 | 6.23 | 1.497 / 81.61 | element 11 |
| 21 | -25.761 | 0.2 | air |  |
| 22 | 45.374 | 1.2 | 1.834 / 37.34 | element 12 |
| 23 | 15.607 | 6.97 | 1.5168 / 64.2 | element 13 |
| 24 | -11535.271 | 34 | air |  |
| 25 | -100 | 3 | 1.7725 / 49.62 | element 14 |
| 26 | -44 | 0.63 | air |  |
| 27 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 28 | infinity | 0.6430037 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.03 | mm | 0.0641 | printed | Table 12 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 15 is where the chief rays cross the axis at the when the light falls on the display as
  the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 111.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
