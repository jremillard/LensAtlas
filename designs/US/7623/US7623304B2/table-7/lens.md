# Projection lens, 13 elements, 15.93 mm, f/2.29

- lens: US7623304B2/table-7
- source: US7623304B2
- example: Table 7 in text.md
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
- Stop: not given in the text. Use surface 16. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.01 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.021 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | 14.422 | 5.57 | air |  |
| 3 | 4012.887 | 3.35 | 1.8061 / 33.27 | element 2 |
| 4 | -44.639 | 0.2 | air |  |
| 5 | -219.663 | 1.2 | 1.72916 / 54.67 | element 3 |
| 6 | 17.344 | 2.65 | air |  |
| 7 | 259.273 | 2.1 | 1.84666 / 23.78 | element 4 |
| 8 | 34.823 | 6.41 | air |  |
| 9 | 360.892 | 4.77 | 1.62004 / 36.3 | element 5 |
| 10 | -33.216 | 2.66 | air |  |
| 11 | -17.354 | 5.18 | 1.497 / 81.61 | element 6 |
| 12 | -16.494 | 3.46 | air |  |
| 13 | 57.11 | 4 | 1.72825 / 28.31 | element 7 |
| 14 | -135.771 | 20.68 | air |  |
| 15 | -35.818 | 1.2 | 1.8042 / 46.5 | element 8 |
| 16 | 19.199 | 4.96 | 1.48749 / 70.45 | element 9 |
| 17 | -31.024 | 7.97 | air |  |
| 18 | 45.447 | 5.92 | 1.497 / 81.61 | element 10 |
| 19 | -26.734 | 0.2 | air |  |
| 20 | 43.045 | 1.2 | 1.8061 / 33.27 | element 11 |
| 21 | 16.228 | 7.01 | 1.48749 / 70.45 | element 12 |
| 22 | -124.966 | 34 | air |  |
| 23 | -100 | 3 | 1.7725 / 49.65 | element 13 |
| 24 | -44 | 0.63 | air |  |
| 25 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 26 | infinity | 0.6429844 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.93 | mm | 0.0637 | printed | Table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 16 is where the chief rays cross the axis at the when the light falls on the display as
  the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 111.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
