# Projection lens, 14 elements, 15.93 mm, f/2.29

- lens: US7672065B2/table-8
- source: US7672065B2
- example: Table 8 in text.md
- type: projection lens
- elements: 14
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
screen side to the display. It has 14 elements with spherical surfaces only. The focal length is
15.93 mm at f/2.29. The last two surfaces are the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 1700 from surface 1.
- Stop: not given in the text. Use surface 14. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.01 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.726 | 1.4 | 1.8061 / 33.27 | element 1 |
| 2 | 15.882 | 4.44 | air |  |
| 3 | 182.859 | 2.52 | 1.80518 / 25.46 | element 2 |
| 4 | -61.465 | 0.2 | air |  |
| 5 | 187.732 | 1.2 | 1.8042 / 46.49 | element 3 |
| 6 | 15.304 | 5.03 | air |  |
| 7 | -27.411 | 2.17 | 1.80518 / 25.46 | element 4 |
| 8 | 18.828 | 8.5 | 1.76182 / 26.61 | element 5 |
| 9 | -28.142 | 0.2 | air |  |
| 10 | 462.242 | 3.15 | 1.801 / 34.97 | element 6 |
| 11 | -54.392 | 4.82 | air |  |
| 12 | -23.852 | 4.45 | 1.48749 / 70.45 | element 7 |
| 13 | -18.669 | 27.33 | air |  |
| 14 | -35.741 | 2.64 | 1.713 / 53.93 | element 8 |
| 15 | -18.527 | 1.64 | air |  |
| 16 | -15.366 | 1 | 1.8061 / 40.73 | element 9 |
| 17 | 24.889 | 5.59 | 1.59551 / 39.23 | element 10 |
| 18 | -33.161 | 0.2 | air |  |
| 19 | 54.524 | 6.29 | 1.497 / 81.61 | element 11 |
| 20 | -22.285 | 0.2 | air |  |
| 21 | 51.035 | 1.2 | 1.8061 / 40.73 | element 12 |
| 22 | 19.166 | 6.27 | 1.48749 / 70.45 | element 13 |
| 23 | -197.696 | 34 | air |  |
| 24 | 35 | 20 | 1.5168 / 64.2 | element 14 |
| 25 | infinity | 0.63 | air |  |
| 26 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 27 | infinity | 0.6245229 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.93 | mm | 0.0637 | printed | Table 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 14 is where the chief rays cross the axis at the when the light falls on the display as
  the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 111.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
