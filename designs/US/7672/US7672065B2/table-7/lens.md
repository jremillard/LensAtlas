# Projection lens, 13 elements, 15.94 mm, f/2.29

- lens: US7672065B2/table-7
- source: US7672065B2
- example: Table 7 in text.md
- type: projection lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 15.94
- f_number: 2.29
- half_field_deg: 32.995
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
- Stop: not given in the text. Use surface 14. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.995 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.379 | 1.2 | 1.801 / 34.97 | element 1 |
| 2 | 14.845 | 5.52 | air |  |
| 3 | -225.975 | 2.44 | 1.80518 / 25.46 | element 2 |
| 4 | -40.518 | 0.2 | air |  |
| 5 | -117.999 | 1.2 | 1.8042 / 46.49 | element 3 |
| 6 | 17.476 | 4.12 | air |  |
| 7 | -48.537 | 1.4 | 1.78472 / 25.72 | element 4 |
| 8 | 16.648 | 8.3 | 1.72047 / 34.71 | element 5 |
| 9 | -41.938 | 2.37 | air |  |
| 10 | 252.668 | 4.09 | 1.76182 / 26.61 | element 6 |
| 11 | -38.078 | 2.59 | air |  |
| 12 | -22.121 | 3.33 | 1.48749 / 70.45 | element 7 |
| 13 | -18.625 | 27.28 | air |  |
| 14 | -204.975 | 7.66 | 1.5168 / 64.2 | element 8 |
| 15 | -20.634 | 1.59 | air |  |
| 16 | -17.025 | 1 | 1.8061 / 40.73 | element 9 |
| 17 | 21.797 | 5.77 | 1.60342 / 38 | element 10 |
| 18 | -36.775 | 0.75 | air |  |
| 19 | 43.917 | 6.36 | 1.497 / 81.61 | element 11 |
| 20 | -23.89 | 0.2 | air |  |
| 21 | 39.854 | 1.2 | 1.834 / 37.34 | element 12 |
| 22 | 16.602 | 7.3 | 1.48749 / 70.45 | element 13 |
| 23 | -142.188 | 34.63 | air |  |
| 24 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 25 | infinity | 0.6222375 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.94 | mm | 0.0638 | printed | Table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 14 is where the chief rays cross the axis at the when the light falls on the display as
  the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 111.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
