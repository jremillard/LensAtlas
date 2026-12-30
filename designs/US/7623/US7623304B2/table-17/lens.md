# Projection lens, 12 elements, 15.93 mm, f/2.29

- lens: US7623304B2/table-17
- source: US7623304B2
- example: Table 17 in text.md
- type: projection lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 15.93
- f_number: 2.29
- half_field_deg: 33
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
- Stop: not given in the text. Use surface 12. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.942 | 1.2 | 1.8042 / 46.49 | element 1 |
| 2 | 15.297 | 5.22 | air |  |
| 3 | -380.238 | 3.18 | 1.8061 / 33.27 | element 2 |
| 4 | -39.46 | 0.2 | air |  |
| 5 | 119.368 | 1.2 | 1.8042 / 46.49 | element 3 |
| 6 | 15.948 | 12.15 | air |  |
| 7 | -370.445 | 2.72 | 1.68893 / 31.16 | element 4 |
| 8 | -49.85 | 2.21 | air |  |
| 9 | -20.331 | 3.65 | 1.48749 / 70.45 | element 5 |
| 10 | -15.732 | 15.6 | air |  |
| 11 | 41.323 | 2.38 | 1.84666 / 23.78 | element 6 |
| 12 | 130.811 | 6.82 | air |  |
| 13 | -23.565 | 1.2 | 1.7433 / 49.23 | element 7 |
| 14 | 20.969 | 7.34 | 1.5168 / 64.2 | element 8 |
| 15 | -29.229 | 0.2 | air |  |
| 16 | 36.976 | 6.34 | 1.497 / 81.61 | element 9 |
| 17 | -27.352 | 0.2 | air |  |
| 18 | 39.53 | 1.28 | 1.84666 / 23.78 | element 10 |
| 19 | 20.523 | 1.53 | air |  |
| 20 | 34.524 | 3.56 | 1.5168 / 64.2 | element 11 |
| 21 | -31362.788 | 34 | air |  |
| 22 | 35 | 20 | 1.5168 / 64.2 | element 12 |
| 23 | infinity | 0.63 | air |  |
| 24 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 25 | infinity | 0.6308059 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.93 | mm | 0.0637 | printed | Table 17 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 12 is where the chief rays cross the axis at the when the light falls on the display as
  the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 111.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
