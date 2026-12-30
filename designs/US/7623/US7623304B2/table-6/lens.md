# Projection lens, 13 elements, 15.93 mm, f/2.29

- lens: US7623304B2/table-6
- source: US7623304B2
- example: Table 6 in text.md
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
| 1 | 23.724 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | 14.336 | 5.24 | air |  |
| 3 | 130.907 | 3.45 | 1.8061 / 33.27 | element 2 |
| 4 | -59.858 | 0.2 | air |  |
| 5 | 333.968 | 1.2 | 1.7725 / 49.62 | element 3 |
| 6 | 14.625 | 3.14 | air |  |
| 7 | 2099.863 | 2.6 | 1.80518 / 25.46 | element 4 |
| 8 | 32.924 | 5.1 | air |  |
| 9 | 264.362 | 7.28 | 1.58144 / 40.89 | element 5 |
| 10 | -33.192 | 2.77 | air |  |
| 11 | -17.025 | 3.96 | 1.48749 / 70.45 | element 6 |
| 12 | -15.477 | 0.24 | air |  |
| 13 | 77.655 | 4 | 1.80518 / 25.46 | element 7 |
| 14 | -135.794 | 22.46 | air |  |
| 15 | -51.55 | 4.25 | 1.8042 / 46.5 | element 8 |
| 16 | 22.396 | 5.05 | 1.48749 / 70.45 | element 9 |
| 17 | -33.897 | 6.64 | air |  |
| 18 | 35.133 | 6.05 | 1.48749 / 70.45 | element 10 |
| 19 | -34.385 | 0.2 | air |  |
| 20 | 50.056 | 1.2 | 1.8061 / 33.27 | element 11 |
| 21 | 16.412 | 7.15 | 1.48749 / 70.45 | element 12 |
| 22 | -90.173 | 34 | air |  |
| 23 | -100 | 3 | 1.7725 / 49.65 | element 13 |
| 24 | -44 | 0.63 | air |  |
| 25 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 26 | infinity | 0.6411709 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.93 | mm | 0.0637 | printed | Table 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 15 is where the chief rays cross the axis at the when the light falls on the display as
  the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 111.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
