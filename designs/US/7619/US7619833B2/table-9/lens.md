# Projection lens, 13 elements, 15.94 mm, f/2.29

- lens: US7619833B2/table-9
- source: US7619833B2
- example: Table 9 in text.md
- type: projection lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 15.94
- f_number: 2.29
- half_field_deg: 32.995
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Casio for a projector with a micromirror display (DMD). The rows run from the
screen side to the display. It has 13 elements with spherical surfaces only. The focal length is
15.94 mm at f/2.29. The last two surfaces are the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 1700 from surface 1.
- Stop: not given in the text. Use surface 14. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.995 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.108 | 2.99 | 1.5168 / 64.2 | element 1 |
| 2 | -2683.657 | 0.2 | air |  |
| 3 | 28.808 | 1.2 | 1.834 / 37.34 | element 2 |
| 4 | 11.155 | 6 | air |  |
| 5 | -90.818 | 2.5 | 1.7725 / 49.62 | element 3 |
| 6 | 28.133 | 2.2 | air |  |
| 7 | -587.226 | 1.58 | 1.834 / 37.34 | element 4 |
| 8 | 13.772 | 6.99 | 1.7725 / 49.62 | element 5 |
| 9 | -190.45 | 2.02 | air |  |
| 10 | 5055.671 | 3.99 | 1.80518 / 25.46 | element 6 |
| 11 | -29.843 | 7.08 | air |  |
| 12 | -21.215 | 3.55 | 1.497 / 81.61 | element 7 |
| 13 | -16.947 | 22.67 | air |  |
| 14 | 100.731 | 3.13 | 1.62299 / 58.12 | element 8 |
| 15 | -34.137 | 1.68 | air |  |
| 16 | -21.403 | 1 | 1.7725 / 49.62 | element 9 |
| 17 | 18.563 | 5.66 | 1.56883 / 56.04 | element 10 |
| 18 | -43.519 | 4.03 | air |  |
| 19 | 44.305 | 6.21 | 1.497 / 81.61 | element 11 |
| 20 | -24.901 | 0.2 | air |  |
| 21 | 45.87 | 1.2 | 1.834 / 37.34 | element 12 |
| 22 | 16.296 | 7.64 | 1.48749 / 70.45 | element 13 |
| 23 | -207.603 | 34.63 | air |  |
| 24 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 25 | infinity | 0.6460773 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.94 | mm | 0.0638 | printed | Table 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 14 is where the chief rays cross the axis at the when the light falls on the display as
  the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 111.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
