# Projection lens, 12 elements, 15.93 mm, f/2.29

- lens: US7623304B2/table-14
- source: US7623304B2
- example: Table 14 in text.md
- type: projection lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 15.93
- f_number: 2.29
- half_field_deg: 33.005
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Casio for a projector with a micromirror display (DMD). The rows run from the
screen side to the display. It has 12 elements with spherical surfaces only. The focal length is
15.93 mm at f/2.29. The last two surfaces are the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 1700 from surface 1.
- Stop: not given in the text. Use surface 13. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.005 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.846 | 1.2 | 1.80518 / 25.46 | element 1 |
| 2 | 14.376 | 5.61 | air |  |
| 3 | -498.171 | 3.26 | 1.7552 / 27.52 | element 2 |
| 4 | -37.849 | 0.2 | air |  |
| 5 | -389.317 | 1.2 | 1.8042 / 46.49 | element 3 |
| 6 | 15.852 | 9.6 | air |  |
| 7 | -255.48 | 5.37 | 1.834 / 37.35 | element 4 |
| 8 | -37.167 | 2.23 | air |  |
| 9 | -18.47 | 3.39 | 1.48749 / 70.45 | element 5 |
| 10 | -15.619 | 10.29 | air |  |
| 11 | 46.651 | 2.39 | 1.84666 / 23.78 | element 6 |
| 12 | 187.637 | 11.4 | air |  |
| 13 | -50.506 | 1.2 | 1.7995 / 42.35 | element 7 |
| 14 | 17.137 | 16.33 | 1.5168 / 64.2 | element 8 |
| 15 | -48.665 | 0.2 | air |  |
| 16 | 39.777 | 5.84 | 1.497 / 81.61 | element 9 |
| 17 | -31.14 | 0.2 | air |  |
| 18 | 33.24 | 1.2 | 1.84666 / 23.78 | element 10 |
| 19 | 19.508 | 1.27 | air |  |
| 20 | 27.719 | 4.31 | 1.48749 / 70.45 | element 11 |
| 21 | -275.767 | 34 | air |  |
| 22 | -100 | 3 | 1.7725 / 49.65 | element 12 |
| 23 | -44 | 0.63 | air |  |
| 24 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 25 | infinity | 0.6413048 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.93 | mm | 0.0637 | printed | Table 14 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 13 is where the chief rays cross the axis at the when the light falls on the display as
  the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 111.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
