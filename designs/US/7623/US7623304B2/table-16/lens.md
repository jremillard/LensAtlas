# Projection lens, 11 elements, 15.93 mm, f/2.29

- lens: US7623304B2/table-16
- source: US7623304B2
- example: Table 16 in text.md
- type: projection lens
- elements: 11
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
screen side to the display. It has 11 elements with spherical surfaces only. The focal length is
15.93 mm at f/2.29. The last two surfaces are the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 1700 from surface 1.
- Stop: not given in the text. Use surface 13. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.01 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.413 | 1.2 | 1.8061 / 33.27 | element 1 |
| 2 | 14.337 | 5.55 | air |  |
| 3 | -784.53 | 3.44 | 1.6398 / 34.57 | element 2 |
| 4 | -34.88 | 0.2 | air |  |
| 5 | -166.996 | 1.2 | 1.8042 / 46.49 | element 3 |
| 6 | 18.218 | 9.34 | air |  |
| 7 | 1079.637 | 4.77 | 1.702 / 40.18 | element 4 |
| 8 | -37.625 | 2.22 | air |  |
| 9 | -18.666 | 3.24 | 1.48749 / 70.45 | element 5 |
| 10 | -15.957 | 14.33 | air |  |
| 11 | 56.029 | 2.37 | 1.80518 / 25.46 | element 6 |
| 12 | 1428.885 | 8.53 | air |  |
| 13 | -44.745 | 6.93 | 1.7859 / 43.93 | element 7 |
| 14 | 20.221 | 6.17 | 1.5168 / 64.2 | element 8 |
| 15 | -40.74 | 5.77 | air |  |
| 16 | 35.589 | 5.88 | 1.48749 / 70.45 | element 9 |
| 17 | -33.616 | 0.2 | air |  |
| 18 | 35.624 | 1.2 | 1.84666 / 23.78 | element 10 |
| 19 | 19.755 | 1.05 | air |  |
| 20 | 26.066 | 4.6 | 1.48749 / 70.45 | element 11 |
| 21 | -186.323 | 34.63 | air |  |
| 22 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 23 | infinity | 0.635233 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.93 | mm | 0.0637 | printed | Table 16 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 13 is where the chief rays cross the axis at the when the light falls on the display as
  the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 111.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
