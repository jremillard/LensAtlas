# Projection lens, 14 elements, 16 mm, f/2.29

- lens: US7619833B2/table-10
- source: US7619833B2
- example: Table 10 in text.md
- type: projection lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 16
- f_number: 2.29
- half_field_deg: 32.895
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Casio for a projector with a micromirror display (DMD). The rows run from the
screen side to the display. It has 14 elements with spherical surfaces only. The focal length is 16
mm at f/2.29. The last two surfaces are the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 1700 from surface 1.
- Stop: not given in the text. Use surface 16. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.895 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.661 | 2.75 | 1.72342 / 37.99 | element 1 |
| 2 | 296.068 | 0.2 | air |  |
| 3 | 38.678 | 1.2 | 1.84666 / 23.78 | element 2 |
| 4 | 12.051 | 5.09 | air |  |
| 5 | 1635.078 | 1.2 | 1.7725 / 49.62 | element 3 |
| 6 | 26.158 | 9.6 | air |  |
| 7 | -431.762 | 1.79 | 1.7725 / 49.62 | element 4 |
| 8 | 39.186 | 2.51 | air |  |
| 9 | -900.519 | 3.72 | 1.80518 / 25.46 | element 5 |
| 10 | -28.864 | 1.98 | air |  |
| 11 | 96.704 | 3.11 | 1.56883 / 56.04 | element 6 |
| 12 | -142.199 | 3.11 | air |  |
| 13 | -29.783 | 3.56 | 1.48749 / 70.45 | element 7 |
| 14 | -19.289 | 22.44 | air |  |
| 15 | -187.062 | 3.37 | 1.48749 / 70.45 | element 8 |
| 16 | -23.585 | 2.83 | air |  |
| 17 | -19.399 | 1.2 | 1.697 / 48.51 | element 9 |
| 18 | 20.275 | 5.86 | 1.48749 / 70.45 | element 10 |
| 19 | -32.409 | 4.37 | air |  |
| 20 | 42.016 | 6.03 | 1.497 / 81.61 | element 11 |
| 21 | -27.058 | 0.2 | air |  |
| 22 | 42.061 | 1.2 | 1.834 / 37.34 | element 12 |
| 23 | 15.654 | 6.98 | 1.48749 / 70.45 | element 13 |
| 24 | -1138.053 | 34 | air |  |
| 25 | -100 | 3 | 1.7725 / 49.62 | element 14 |
| 26 | -44 | 0.63 | air |  |
| 27 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 28 | infinity | 0.622714 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16 | mm | 0.064 | printed | Table 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 16 is where the chief rays cross the axis at the when the light falls on the display as
  the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 111.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
