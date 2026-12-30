# Projection lens, 14 elements, 15.6 mm, f/2.29

- lens: US7619833B2/table-13
- source: US7619833B2
- example: Table 13 in text.md
- type: projection lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 15.6
- f_number: 2.29
- half_field_deg: 33.56
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Casio for a projector with a micromirror display (DMD). The rows run from the
screen side to the display. It has 14 elements with spherical surfaces only. The focal length is
15.6 mm at f/2.29. The last two surfaces are the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 1700 from surface 1.
- Stop: not given in the text. Use surface 15. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.56 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.868 | 2.72 | 1.6968 / 55.46 | element 1 |
| 2 | 144.658 | 0.2 | air |  |
| 3 | 36.327 | 1.2 | 1.84666 / 23.78 | element 2 |
| 4 | 14.203 | 4.05 | air |  |
| 5 | 102.552 | 1.2 | 1.62041 / 60.34 | element 3 |
| 6 | 14.652 | 10.68 | air |  |
| 7 | 194.062 | 2.5 | 1.7725 / 49.62 | element 4 |
| 8 | 33.926 | 2.66 | air |  |
| 9 | -191.41 | 4.5 | 1.80518 / 25.46 | element 5 |
| 10 | -26.231 | 0.2 | air |  |
| 11 | 167.941 | 3.5 | 1.80518 / 25.46 | element 6 |
| 12 | -748.76 | 3.78 | air |  |
| 13 | -24.088 | 4.6 | 1.48749 / 70.45 | element 7 |
| 14 | -17.558 | 17.43 | air |  |
| 15 | -183.652 | 3.49 | 1.48749 / 70.45 | element 8 |
| 16 | -20.557 | 2.49 | air |  |
| 17 | -17.212 | 2.07 | 1.697 / 48.51 | element 9 |
| 18 | 21.513 | 6.67 | 1.48749 / 70.45 | element 10 |
| 19 | -33.387 | 0.48 | air |  |
| 20 | 40.968 | 6.7 | 1.497 / 81.61 | element 11 |
| 21 | -25.427 | 0.2 | air |  |
| 22 | 44.282 | 1.2 | 1.834 / 37.34 | element 12 |
| 23 | 16.377 | 5.97 | 1.48749 / 70.45 | element 13 |
| 24 | 80.263 | 34 | air |  |
| 25 | 35 | 20 | 1.6968 / 55.46 | element 14 |
| 26 | infinity | 0.63 | air |  |
| 27 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 28 | infinity | 0.6062901 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.6 | mm | 0.0624 | printed | Table 13 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 15 is where the chief rays cross the axis at the when the light falls on the display as
  the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 111.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
