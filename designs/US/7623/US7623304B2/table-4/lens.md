# Projection lens, 13 elements, 15.94 mm, f/2.29

- lens: US7623304B2/table-4
- source: US7623304B2
- example: Table 4 in text.md
- type: projection lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 15.94
- f_number: 2.29
- half_field_deg: 32.985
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
- Stop: not given in the text. Use surface 15. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.985 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.162 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | 14.229 | 5.1 | air |  |
| 3 | 91.351 | 3.66 | 1.8061 / 33.27 | element 2 |
| 4 | -60.65 | 0.2 | air |  |
| 5 | -419.942 | 1.2 | 1.7725 / 49.62 | element 3 |
| 6 | 14.998 | 3.08 | air |  |
| 7 | 429.105 | 1.2 | 1.6727 / 32.17 | element 4 |
| 8 | 29.908 | 6.95 | air |  |
| 9 | 1428.773 | 6.4 | 1.58144 / 40.89 | element 5 |
| 10 | -29.755 | 2.29 | air |  |
| 11 | -17.754 | 3.39 | 1.5168 / 64.2 | element 6 |
| 12 | -15.855 | 0.2 | air |  |
| 13 | 72.581 | 2.78 | 1.80518 / 25.46 | element 7 |
| 14 | -751.056 | 22.75 | air |  |
| 15 | -44.06 | 1.2 | 1.8042 / 46.5 | element 8 |
| 16 | 23.373 | 5.21 | 1.48749 / 70.45 | element 9 |
| 17 | -28.004 | 6.35 | air |  |
| 18 | 39.339 | 10 | 1.48749 / 70.45 | element 10 |
| 19 | -31.348 | 0.2 | air |  |
| 20 | 44.042 | 1.2 | 1.8061 / 33.27 | element 11 |
| 21 | 16.48 | 6.89 | 1.48749 / 70.45 | element 12 |
| 22 | -138.881 | 34 | air |  |
| 23 | -100 | 3 | 1.7725 / 49.65 | element 13 |
| 24 | -44 | 0.63 | air |  |
| 25 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 26 | infinity | 0.6467231 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.94 | mm | 0.0638 | printed | Table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 15 is where the chief rays cross the axis at the when the light falls on the display as
  the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 111.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
