# Projection lens, 14 elements, 15.94 mm, f/2.29

- lens: US7619833B2/table-8
- source: US7619833B2
- example: Table 8 in text.md
- type: projection lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 15.94
- f_number: 2.29
- half_field_deg: 32.98
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Casio for a projector with a micromirror display (DMD). The rows run from the
screen side to the display. It has 14 elements with spherical surfaces only. The focal length is
15.94 mm at f/2.29. The last two surfaces are the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 1700 from surface 1.
- Stop: not given in the text. Use surface 14. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.98 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.219 | 3.36 | 1.5168 / 64.2 | element 1 |
| 2 | 96.846 | 0.2 | air |  |
| 3 | 24.269 | 1.2 | 1.834 / 37.34 | element 2 |
| 4 | 11.797 | 5.26 | air |  |
| 5 | 2398.608 | 1.2 | 1.7725 / 49.62 | element 3 |
| 6 | 16.248 | 3.62 | air |  |
| 7 | -55.221 | 2.87 | 1.834 / 37.34 | element 4 |
| 8 | 13.987 | 7.29 | 1.7725 / 49.62 | element 5 |
| 9 | -77.881 | 0.33 | air |  |
| 10 | 201.51 | 6.1 | 1.80518 / 25.46 | element 6 |
| 11 | -28.798 | 6.45 | air |  |
| 12 | -21.387 | 3.62 | 1.497 / 81.61 | element 7 |
| 13 | -17.18 | 18.88 | air |  |
| 14 | -55.714 | 2.54 | 1.62299 / 58.12 | element 8 |
| 15 | -26.573 | 1.88 | air |  |
| 16 | -16.667 | 1 | 1.7725 / 49.62 | element 9 |
| 17 | 21.993 | 5.81 | 1.56883 / 56.04 | element 10 |
| 18 | -28.48 | 1.46 | air |  |
| 19 | 52.61 | 6.6 | 1.497 / 81.61 | element 11 |
| 20 | -22.687 | 0.2 | air |  |
| 21 | 60.014 | 1.2 | 1.834 / 37.34 | element 12 |
| 22 | 19.687 | 6.77 | 1.48749 / 70.45 | element 13 |
| 23 | -134.224 | 34 | air |  |
| 24 | 35 | 20 | 1.5168 / 64.2 | element 14 |
| 25 | infinity | 0.63 | air |  |
| 26 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 27 | infinity | 0.6222944 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.94 | mm | 0.0638 | printed | Table 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 14 is where the chief rays cross the axis at the when the light falls on the display as
  the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 111.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
