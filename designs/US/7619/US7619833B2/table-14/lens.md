# Projection lens, 13 elements, 15.5 mm, f/2.29

- lens: US7619833B2/table-14
- source: US7619833B2
- example: Table 14 in text.md
- type: projection lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 15.5
- f_number: 2.29
- half_field_deg: 33.73
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Casio for a projector with a micromirror display (DMD). The rows run from the
screen side to the display. It has 13 elements with spherical surfaces only. The focal length is
15.5 mm at f/2.29. The last two surfaces are the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 1700 from surface 1.
- Stop: not given in the text. Use surface 15. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.73 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 84.018 | 2.5 | 1.6968 / 55.46 | element 1 |
| 2 | 715.149 | 0.2 | air |  |
| 3 | 30.539 | 1.2 | 1.84666 / 23.78 | element 2 |
| 4 | 11.751 | 5.41 | air |  |
| 5 | -938.583 | 1.2 | 1.62041 / 60.34 | element 3 |
| 6 | 24.27 | 9.94 | air |  |
| 7 | 206.317 | 1.2 | 1.7725 / 49.62 | element 4 |
| 8 | 34.447 | 2.06 | air |  |
| 9 | 184.473 | 4.01 | 1.80518 / 25.46 | element 5 |
| 10 | -30.266 | 0.2 | air |  |
| 11 | -2130.369 | 1.97 | 1.80518 / 25.46 | element 6 |
| 12 | -202.442 | 5.88 | air |  |
| 13 | -23.79 | 3.41 | 1.48749 / 70.45 | element 7 |
| 14 | -17.246 | 16.29 | air |  |
| 15 | 114.738 | 3.91 | 1.48749 / 70.45 | element 8 |
| 16 | -20.831 | 1 | air |  |
| 17 | -19.543 | 1.2 | 1.697 / 48.51 | element 9 |
| 18 | 18.384 | 5.19 | 1.48749 / 70.45 | element 10 |
| 19 | -47.835 | 7.56 | air |  |
| 20 | 41.868 | 5.88 | 1.497 / 81.61 | element 11 |
| 21 | -28.528 | 0.2 | air |  |
| 22 | 48.42 | 1.2 | 1.834 / 37.34 | element 12 |
| 23 | 16.235 | 7.43 | 1.48749 / 70.45 | element 13 |
| 24 | -104.619 | 34.63 | air |  |
| 25 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 26 | infinity | 0.6220609 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.5 | mm | 0.062 | printed | Table 14 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 15 is where the chief rays cross the axis at the when the light falls on the display as
  the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 111.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
